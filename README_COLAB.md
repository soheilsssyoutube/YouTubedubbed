# Persian AI Dubbing — Real Multi-Speaker Voice Cloning

## Quick Start (Google Colab)

**Persian step-by-step guide: [COLAB_GUIDE_FA.md](COLAB_GUIDE_FA.md)**

1. Open the notebook from GitHub in Colab (link in the guide).
2. Runtime → Change runtime type → T4 GPU.
3. Run Cell 1 and Cell 2 only.
4. **Runtime → Restart session** (required after Cell 2).
5. Run Cell 3 onward. Do not use "Run all" before the restart.
6. Paste your HuggingFace token (Cell 4), upload your video (Cell 5).
7. Download `FINAL_PERSIAN_DUB.mp4` at the end.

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

## Troubleshooting: `libcudart.so.12` / `libtorchaudio.so` errors

Symptom:
```
OSError: libcudart.so.12: cannot open shared object file
OSError: Could not load this library: .../torchaudio/lib/libtorchaudio.so
```

Cause: Colab's preinstalled torch/torchaudio was mixed with another torch build
(often left behind by an interrupted install), so torchaudio's native library
cannot find the CUDA 12 runtime that torch 2.8.0 needs.

Fix (already built into CELL 2 of the notebook):
1. Runtime → **Disconnect and delete runtime** (a polluted runtime cannot be repaired in place).
2. Runtime → Change runtime type → **T4 GPU**.
3. Run Cell 1, then Cell 2. Cell 2 removes the whole torch family, reinstalls
   `torch==2.8.0 / torchaudio==2.8.0 / torchvision==0.23.0` together with their
   NVIDIA runtime dependencies, and verifies in a fresh process that
   `torchaudio` loads its native library. It stops with a clear message if not.
4. If Colab shows "Restart runtime", restart once, then continue from Cell 3.

Do not run Cell 2 piece by piece on a runtime that has already failed.

## Notes on the final mix

- The dubbed Persian speech is mixed into the output at full level; the
  original background (music/SFX from Demucs `no_vocals`) is ducked under it.
- The original speech track is not kept in the output. Verify the result by
  listening to `FINAL_PERSIAN_DUB.mp4` and checking `FINAL_QUALITY_REPORT.json`.
- Voice cloning is zero-shot OmniVoice from a short English reference clip.
  Timbre similarity is strong, but exact identity and emotion are not guaranteed.
