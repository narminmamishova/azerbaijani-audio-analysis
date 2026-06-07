# Narmin Audio Dataset Analysis

Exploratory analysis of a segmented Azerbaijani speech dataset with 27 speakers and ~9,800 audio clips.

## Project structure

```
azerbaijani-audio-analysis/
├── analysis.ipynb          # Main analysis notebook
├── convert_ogg_to_wav.py   # Batch OGG → WAV converter
├── requirements.txt
└── outputs/                # Generated plots and CSVs
    ├── speaker_overview.png
    ├── distribution.png
    ├── word_frequency.png
    ├── span_word_corr.png
    ├── audio_features_per_speaker.png
    ├── mfcc_heatmap.png
    ├── speech_rate.png
    ├── example_waveform.png
    └── audio_features.csv
```

Expected data layout (outside this repo):

```
Data/
├── {speaker_id}/
│   └── {speaker_id}_{start}_{end}_{hash}.ogg
└── transcripts.txt          # format: <filename> <text>
```

## Dataset at a glance

| Metric | Value |
|---|---|
| Speakers | 27 |
| Audio segments | 9,773 |
| Total tokens | 71,521 |
| Unique vocabulary | 23,404 |
| Avg words / segment | 7.3 |
| Est. total audio | ~14.4 h |

## Notebook walkthrough

| Section | What it does |
|---|---|
| 1. Setup | Imports, paths, output dir |
| 1.5 OGG → WAV | Dry-run preview / batch conversion |
| 2. Load transcriptions | Parse `transcripts.txt`, build DataFrame |
| 3. Dataset overview | Segments, span, and word counts per speaker |
| 4. Duration distribution | Histograms of span and word count |
| 5. Text analysis | Token frequency, vocabulary richness, TTR per speaker |
| 6. Span vs words | Scatter plot and correlation matrix |
| 7. Audio feature extraction | RMS, ZCR, spectral centroid, MFCCs (sampled) |
| 8. Features per speaker | Box plots for each audio feature |
| 9. MFCC profiles | Heatmap of mean MFCCs per speaker |
| 10. Duration vs span | Checks whether span index maps to real time |
| 11. Speech rate | Words-per-minute estimates per speaker |
| 12. Waveform / spectrogram | Waveform, mel spectrogram, and MFCC for one clip |
| 13. Summary report | Printed totals |

## OGG → WAV converter (standalone)

```bash
python3 convert_ogg_to_wav.py <ogg_dataset_folder> [wav_output_folder]
```

Converts every `.ogg` file in each speaker sub-folder to `.wav`, preserving the folder structure. If no output folder is given, WAV files are written to `../WAV_Files/` relative to the dataset root.

## Setup

```bash
pip install -r requirements.txt
jupyter lab analysis.ipynb
```

`ffmpeg` must be installed and on `PATH` for `pydub` to read OGG files:

```bash
# Ubuntu/Debian
sudo apt install ffmpeg

# macOS
brew install ffmpeg
```
