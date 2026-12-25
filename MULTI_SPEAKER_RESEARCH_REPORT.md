# Multi-Speaker AI Dubbing — Free + Keyless Research Report

## Research Scope
Explored beyond Android/Termux to find FREE + KEYLESS solutions for true multi-speaker AI dubbing with voice cloning, speaker diarization, source separation, and prosody transfer.

---

## 1. Free GPU Cloud / Notebook Platforms

| Platform | Free GPU | GPU Type | Runtime Limit | API Key? | Account? | Automation? | Persian VC? |
|----------|----------|----------|---------------|----------|----------|-------------|-------------|
| Google Colab Free | ✅ Yes | T4 (16GB) | 12h session | No (Google account) | Yes (Google) | ⚠️ Manual | ✅ (run any model) |
| Kaggle Notebooks | ✅ Yes | P100 (16GB) | 30h/week | No (Kaggle account) | Yes (Kaggle) | ⚠️ Manual | ✅ (run any model) |
| HuggingFace Spaces (ZeroGPU) | ✅ Yes | A10G (24GB) | 60-120s/request | No | No (public) | ✅ Gradio API | ✅ (OmniVoice) |
| Lightning AI | ⚠️ Limited | T4 | 22h/month | No | Yes | ⚠️ Manual | ✅ |
| SageMaker Studio Lab | ✅ Yes | T4 (16GB) | 12h session | No | Yes (AWS) | ⚠️ Manual | ✅ |
| Google Colab Pro | ✅ Yes | V100/A100 | Longer | No | Yes (paid) | ⚠️ Manual | ✅ |

### Key Finding: Google Colab Free
- **Best option for running heavy models** without API keys
- Free T4 GPU (16GB VRAM) for 12 hours per session
- Can run: Whisper, pyannote, Demucs, OmniVoice, F5-TTS, NLLB
- Requires Google account (free) but no API key
- Manual interaction required (can't fully automate from Termux)
- Can upload/download files

### Key Finding: HuggingFace Spaces (ZeroGPU)
- **Best option for automation** from Termux
- Free GPU via ZeroGPU (A10G 24GB)
- No account needed for public spaces
- Gradio API can be called from Python
- Session limits: 60-120 seconds per request
- OmniVoice Space supports 600+ languages including Persian

---

## 2. Voice Cloning Models (Detailed Comparison)

| Model | Persian? | Zero-Shot VC? | Multi-Speaker? | GPU? | VRAM | Size | License | Commercial? | Free? | API Key? | HF Space? |
|-------|----------|---------------|----------------|------|------|------|---------|-------------|-------|----------|-----------|
| OmniVoice (k2-fsa) | ✅ 600+ langs | ✅ 5-15s ref | ✅ Per-speaker | Yes | 8GB+ | ~2GB | Apache-2.0 | ✅ Yes | ✅ Yes | No | ✅ ZeroGPU |
| OmniVoice Persian (Merikh) | ✅ Persian-specific | ✅ 8-12s ref | ✅ Per-speaker | Yes | 8GB+ | ~2GB | MIT | ✅ Yes | ✅ Yes | No | ❌ No |
| F5-TTS | ❌ (EN/ZH) | ✅ | ✅ | Yes | 8GB+ | 1.3GB | CC-BY-NC 4.0 | ❌ No | ✅ Yes | No | ✅ ZeroGPU |
| VoxCPM2 | ❓ Unknown | ❓ | ❓ | Yes | Unknown | Unknown | Unknown | Unknown | ❓ | ❓ | ❌ No |
| MOSS-TTS-Nano | ❓ Unknown | ❓ | ❓ | Yes | Unknown | Unknown | Unknown | Unknown | ❓ | ❓ | ❌ No |
| Pocket TTS Farsi v2 | ❓ Unknown | ❓ | ❓ | Unknown | Unknown | Unknown | Unknown | Unknown | ❓ | ❓ | ❌ No |
| Audio8 | ❓ Unknown | ❓ | ❓ | Unknown | Unknown | Unknown | Unknown | Unknown | ❓ | ❓ | ❌ No |
| Chatterbox | ❌ (23 langs, no FA) | ✅ | ✅ | Yes | 8GB+ | 1GB+ | MIT | ✅ Yes | ✅ Yes | No | ✅ Yes |
| XTTS-v2 | ⚠️ (limited) | ✅ | ✅ | Yes | 8GB+ | 2GB+ | Coqui CPML | ⚠️ Registration | ✅ Yes | No | ✅ Yes |
| Edge-TTS | ✅ (2 voices) | ❌ (prebuilt) | ❌ (2 voices) | No | 0 | 0 | Free | ✅ Yes | ✅ Yes | No | N/A |

### Best Voice Cloning: OmniVoice
- **Persian support:** ✅ (600+ languages including Persian)
- **Voice cloning:** ✅ (5-15s reference audio)
- **Multi-speaker:** ✅ (per-speaker reference)
- **Free:** ✅ (Apache-2.0, no API key)
- **HF Space:** ✅ (ZeroGPU, free)
- **Limitation:** API calls sometimes fail (ZeroGPU session limits)

---

## 3. Speaker Diarization

| Option | Free? | API Key? | GPU? | Quality | Mobile? |
|--------|-------|----------|------|---------|---------|
| pyannote.audio | ✅ | ⚠️ (HF token for model) | Yes | Excellent | ❌ |
| WhisperX | ✅ | No | Yes | Excellent | ❌ |
| SpeechBrain | ✅ | No | Yes | Good | ❌ |
| NeMo | ✅ | No | Yes | Good | ❌ |
| Energy-based VAD | ✅ | No | No | Poor | ✅ |

### Best: pyannote.audio (via WhisperX)
- **Quality:** Excellent (state-of-the-art)
- **Requirement:** HuggingFace token (free, but still a "key")
- **GPU:** Required for reasonable speed
- **Runs on:** Colab Free, Kaggle, HF Spaces (with ZeroGPU)

---

## 4. Source Separation

| Option | Free? | API Key? | GPU? | Quality | Mobile? |
|--------|-------|----------|------|---------|---------|
| Demucs (htdemucs) | ✅ | No | Yes | Excellent | ❌ (needs sphn/Rust) |
| Spleeter | ✅ | No | Yes | Good | ❌ (needs TF) |
| FFmpeg spectral | ✅ | No | No | Poor | ✅ |
| Volume reduction | ✅ | No | No | Basic | ✅ |

### Best: Demucs
- **Quality:** Excellent (state-of-the-art)
- **Requirement:** GPU for reasonable speed
- **Runs on:** Colab Free, Kaggle, HF Spaces
- **License:** MIT

---

## 5. STT with Timestamps

| Option | Free? | API Key? | GPU? | Word Timestamps? | Mobile? |
|--------|-------|----------|------|------------------|---------|
| Whisper (large-v3) | ✅ | No | Yes | ✅ | ❌ (heavy) |
| faster-whisper | ✅ | No | Yes | ✅ | ❌ (Rust) |
| WhisperX | ✅ | No | Yes | ✅ (forced align) | ❌ |
| Google Web Speech | ✅ | No (demo key) | No | ❌ | ✅ |
| Vosk | ✅ | No | No | ✅ | ❌ (Python 3.7-3.8) |

### Best: Whisper (via WhisperX for word timestamps)
- **Quality:** Excellent
- **Word timestamps:** ✅ (WhisperX provides forced alignment)
- **Runs on:** Colab Free, Kaggle, HF Spaces

---

## 6. Translation (EN→FA)

| Option | Free? | API Key? | Quality | Mobile? |
|--------|-------|----------|---------|---------|
| MyMemory | ✅ | No | Basic | ✅ |
| NLLB-200 | ✅ | No | Good | ❌ (2GB+) |
| MADLAD-400 | ✅ | No | Good | ❌ (heavy) |
| SeamlessM4T | ✅ | No | Good | ❌ (heavy) |
| Google Translate (scrape) | ❌ | Rate limited | Good | ❌ |

### Best: NLLB-200 (on free GPU) or MyMemory (on mobile)
- **NLLB:** Better quality, runs on Colab/Kaggle
- **MyMemory:** Works on mobile, 5000 chars/day

---

## 7. COMPREHENSIVE COMPARISON TABLE

| Solution | Voice Clone | Multi-Speaker | Persian | Prosody | GPU | Free | API Key | Browser | Automation | Mobile? |
|----------|-------------|---------------|---------|---------|-----|------|---------|---------|------------|---------|
| **Colab + OmniVoice + pyannote + Demucs + Whisper** | ✅ | ✅ | ✅ | ⚠️ | Yes (free) | ✅ | No | No | ⚠️ Manual | ❌ |
| **Kaggle + same stack** | ✅ | ✅ | ✅ | ⚠️ | Yes (free) | ✅ | No | No | ⚠️ Manual | ❌ |
| **HF Space OmniVoice (ZeroGPU)** | ✅ | ⚠️ (manual) | ✅ | ⚠️ | Yes (free) | ✅ | No | ✅ | ✅ Gradio API | ✅ |
| **voice-studio (local)** | ✅ | ✅ | ✅ | ⚠️ | Yes | ✅ | No | No | ❌ | ❌ |
| **ai-video-translator (web)** | ✅ | ✅ | ✅ | ⚠️ | Cloud | ❌ (paid) | Yes | ✅ | ✅ | ✅ |
| **Current pipeline (Edge-TTS)** | ❌ | ❌ | ✅ | ❌ | No | ✅ | No | No | ✅ | ✅ |

---

## 8. RECOMMENDED ARCHITECTURE

### Best Option: Google Colab Free + Full Open-Source Stack

```
Android/Termux
    ↓ (upload video via Google Drive or direct)
Google Colab Free (T4 GPU, 12h session)
    ↓
WhisperX (STT + word timestamps + speaker diarization)
    ↓
pyannote (speaker diarization refinement)
    ↓
Demucs (source separation: vocals + music/SFX)
    ↓
NLLB-200 (EN→FA translation, context-aware)
    ↓
OmniVoice (per-speaker voice cloning, Persian)
    ↓
Per-segment timing (FFmpeg atempo)
    ↓
Audio mixing (music/SFX + Persian TTS)
    ↓
Final MP4
    ↓ (download)
Android/Termux
```

### Why This Option
1. **Free GPU** (T4, 16GB VRAM) — runs all models
2. **No API keys** — all models are open-source
3. **Full pipeline** — diarization, separation, STT, translation, cloning
4. **Persian support** — OmniVoice supports 600+ languages
5. **Multi-speaker** — per-speaker reference extraction + cloning
6. **No cost** — Google Colab Free is free (with Google account)

### Limitations
1. **Manual interaction** — Need to run Colab notebook manually
2. **Session limit** — 12 hours max, then restart
3. **GPU availability** — Not guaranteed during peak times
4. **Upload/download** — Need to transfer files to/from Colab
5. **Automation** — Can't fully automate from Termux (but can use Colab's API)

### Alternative: HuggingFace Space OmniVoice (ZeroGPU)
- **Pros:** Fully automatable from Termux via Gradio API, no account needed
- **Cons:** API calls sometimes fail, session limits (60-120s), single-speaker per request
- **Best for:** Quick voice cloning tests, not full pipeline

---

## 9. DETAILED FEASIBILITY FOR COLAB APPROACH

### Models to Run on Colab Free (T4 GPU)

| Model | Purpose | Size | VRAM | Speed (T4) |
|-------|---------|------|------|------------|
| Whisper large-v3 | STT | 3GB | 10GB | ~1x realtime |
| pyannote 3.1 | Diarization | 1GB | 4GB | ~0.5x realtime |
| Demucs htdemucs | Separation | 80MB | 4GB | ~0.3x realtime |
| NLLB-200 (1.3B) | Translation | 2.6GB | 6GB | ~100 sent/s |
| OmniVoice | Voice cloning | 2GB | 8GB | ~0.5x realtime |

### Total VRAM needed: ~10GB (fits in T4's 16GB)
### Total storage needed: ~8GB (fits in Colab's 100GB)
### Total processing time for 60s video: ~5-10 minutes

### Compatibility
- ✅ Google Colab Free: T4 GPU, 12h session, 100GB storage
- ✅ Python 3.10+ (Colab uses 3.10)
- ✅ All models available on PyPI/HuggingFace
- ✅ No API keys needed (models are public)
- ⚠️ pyannote needs HuggingFace token (free, but technically a "key")

### The pyannote Token Issue
- pyannote models require accepting terms on HuggingFace
- This requires a free HuggingFace account + token
- This violates the "no API key" requirement
- **Alternative:** Use WhisperX's built-in diarization (uses pyannote under the hood, same token requirement)
- **Alternative 2:** Use SpeechBrain for diarization (no token needed, lower quality)

---

## 10. FINAL RECOMMENDATION

### Best Option: Google Colab Free

**Why:**
1. Free GPU (T4, 16GB VRAM) — runs all needed models
2. No API keys (except free HuggingFace token for pyannote, which can be avoided with SpeechBrain)
3. Full pipeline: WhisperX + Demucs + NLLB + OmniVoice
4. Multi-speaker voice cloning with per-speaker reference
5. Source separation (Demucs) for music/SFX preservation
6. Word-level timestamps (WhisperX)
7. Persian support (OmniVoice, 600+ languages)

**Limitations:**
1. Requires Google account (free)
2. Manual interaction (run notebook)
3. 12-hour session limit
4. Need to upload/download files
5. Can't fully automate from Termux

### Runner-Up: HuggingFace Space OmniVoice (ZeroGPU)
- Fully automatable from Termux
- No account needed
- But: API unreliable, single-speaker per request, no diarization/separation

### NOT Recommended: Current Android/Termux Pipeline
- Voice-over quality only
- No voice cloning, no diarization, no separation
- Edge-TTS prebuilt voices only

---

## 11. NEXT STEPS

1. Create a Google Colab notebook with the full pipeline
2. Test on a 20-30 second multi-speaker video
3. Verify voice cloning quality per speaker
4. Report results

### No models installed yet. No code changes made.
### This is a research report only.
"
