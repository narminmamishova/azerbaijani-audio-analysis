"""
OGG → WAV converter for the Narmin dataset.
Adapted from: https://github.com/narminmamishova/Convert-Ogg-file-to-Wav-file
"""

import os
import sys
from pathlib import Path
from pydub import AudioSegment
from tqdm import tqdm


def create_wav_folder(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def convert_to_wav(ogg_path: Path, wav_path: Path) -> bool:
    """Convert a single .ogg file to .wav. Returns True on success."""
    try:
        aud = AudioSegment.from_ogg(str(ogg_path))
        out = wav_path / (ogg_path.stem + '.wav')
        aud.export(str(out), format='wav')
        return True
    except Exception as e:
        print(f'  [SKIP] {ogg_path.name}: {e}')
        return False


def convert_speaker_folder(ogg_folder: Path, wav_root: Path) -> dict:
    """
    Convert all .ogg files in ogg_folder.
    WAV files land in wav_root / ogg_folder.name/.
    Returns {'ok': int, 'skip': int}.
    """
    wav_folder = create_wav_folder(wav_root / ogg_folder.name)
    ogg_files  = sorted(ogg_folder.glob('*.ogg'))

    ok = skip = 0
    for ogg_file in tqdm(ogg_files, desc=ogg_folder.name, leave=False):
        if convert_to_wav(ogg_file, wav_folder):
            ok += 1
        else:
            skip += 1
    return {'ok': ok, 'skip': skip}


def convert_dataset(data_root: Path, wav_root: Path | None = None) -> None:
    """
    Convert every speaker folder under data_root.
    WAV files are written to wav_root (default: data_root/../WAV_Files).
    """
    if wav_root is None:
        wav_root = data_root.parent / 'WAV_Files'

    speaker_folders = sorted(
        p for p in data_root.iterdir()
        if p.is_dir()
    )

    if not speaker_folders:
        print('No speaker folders found under', data_root)
        return

    print(f'Converting {len(speaker_folders)} speaker folders')
    print(f'Source : {data_root}')
    print(f'Output : {wav_root}\n')

    total_ok = total_skip = 0
    for folder in tqdm(speaker_folders, desc='Speakers'):
        result = convert_speaker_folder(folder, wav_root)
        total_ok   += result['ok']
        total_skip += result['skip']

    print(f'\nDone.  Converted: {total_ok:,}   Skipped: {total_skip:,}')
    print(f'WAV files saved to: {wav_root.resolve()}')


# ── CLI usage ──────────────────────────────────────────────────────────
if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python3 convert_ogg_to_wav.py <ogg_dataset_folder> [wav_output_folder]')
        sys.exit(1)

    data_root = Path(sys.argv[1])
    wav_root  = Path(sys.argv[2]) if len(sys.argv) > 2 else None

    if not data_root.exists():
        print(f'Error: folder not found: {data_root}')
        sys.exit(1)

    convert_dataset(data_root, wav_root)
