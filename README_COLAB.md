# Persian AI Dubbing — Real Multi-Speaker Voice Cloning

## Quick Start (Google Colab)

1. Open `REAL_PERSIAN_DUBBING_COLAB.ipynb` in Google Colab
2. Runtime → Change runtime type → T4 GPU
3. Run Cell 1 (GPU check) — verify GPU is available
4. Run Cell 2 (install dependencies) — wait ~5 minutes
5. Run Cell 3 (configuration) — enter your HuggingFace token
6. Upload your video (or use existing `real_test/video.mp4`)
7. Run All remaining cells
8. Download `FINAL_PERSIAN_DUB.mp4`

## Requirements

- Google Colab Free (T4 GPU) or better
- HuggingFace token (free, from huggingface.co → Settings → Access Tokens)
- Video file (English, with 2+ speakers)

## Pipeline

```
VIDEO → Audio Extraction → Source Separation (Demucs) → Speaker Diarization (pyannote)
  → ASR (WhisperX) → Word Timestamps → Persian Translation (NLLB-200)
  → Per-Speaker Voice Cloning (OmniVoice) → Duration Alignment
  → Speech Replacement → Music/SFX Restoration → Final MP4
```

## Files

- `REAL_PERSIAN_DUBBING_COLAB.ipynb` — Main Colab notebook
- `configs/pipeline.yaml` — Pipeline configuration
- `pipeline/voice_cloning.py` — Voice cloning backend abstraction
- `requirements-colab.txt` — Pinned dependencies
- `.github/workflows/validate.yml` — CI validation

## No API Keys Required

All models are free and open-source:
- WhisperX: Apache-2.0
- Demucs: MIT
- NLLB-200: CC-BY-NC 4.0 (non-commercial)
- OmniVoice: Apache-2.0
- pyannote: MIT (requires free HF token for model download)

## Limitations

- Requires GPU (T4 or better)
- HF token required for speaker diarization (free)
- Voice cloning quality depends on reference audio quality
- Processing time: ~5-10 minutes for 60s video
"
