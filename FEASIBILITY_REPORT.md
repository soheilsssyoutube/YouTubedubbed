# Multi-Speaker AI Dubbing — Feasibility Report

## Environment
- **Device:** Android, ARM64 (aarch64), 8 CPU cores
- **Python:** 3.14.11
- **RAM:** 11 GB total, ~3.6 GB available
- **Storage:** ~9.7 GB available
- **GPU:** None (CPU only)
- **API Keys:** None (all free/keyless)
- **Compilers:** clang/gcc available but shell blocks access to toolchain paths

---

## HONEST ASSESSMENT

**True multi-speaker AI dubbing with voice cloning is NOT feasible on Android/Termux without API keys.**

The key blockers are:

1. **No Persian voice cloning on mobile:** The only Persian voice cloning (OmniVoice adapted, F5-TTS Persian) requires 10-15GB disk, 16GB RAM, and GPU. No lightweight alternative exists.

2. **No speaker diarization on mobile:** pyannote.audio (the standard) requires HuggingFace token + 1GB+ model + heavy dependencies. No lightweight alternative works on ARM64/Python 3.14.

3. **No source separation on mobile:** Demucs requires sphn (Rust dependency) which can't be installed. No lightweight alternative provides quality separation.

4. **No STT with word timestamps:** faster-whisper/openai-whisper can't install (Rust/numba). Google Web Speech API has no word timestamps.

5. **No prosody transfer:** No open-source model provides prosody/emotion transfer for Persian on mobile.

---

## What IS Feasible (Current Pipeline Improvements)

### 1. Better Speaker Detection (Lightweight)
- Use energy-based VAD (Voice Activity Detection) to find speech segments
- Use simple spectral clustering to group segments by speaker
- Limitation: Only works for clearly separated speakers, no overlap handling

### 2. Different Voices Per Speaker (Edge-TTS)
- Edge-TTS has 2 Persian voices: DilaraNeural (female), FaridNeural (male)
- Can assign male/female voices based on pitch detection
- Limitation: Only 2 voices, not true voice cloning

### 3. Better Timing (Per-Segment)
- Align each segment individually instead of global atempo
- Use FFmpeg atempo per segment
- Limitation: Still approximate, not word-level

### 4. Pronunciation Dictionary
- JSON file for phonetic overrides
- Applied before TTS generation
- Works with Edge-TTS

### 5. Context-Aware Translation
- Send longer context to MyMemory
- Use sentence-level translation instead of word-level
- Limitation: MyMemory quality is basic

### 6. Improved Audio Mixing
- Duck music during speech (sidechain compression)
- Normalize loudness (LUFS)
- Fade in/out for smooth transitions

---

## Component-by-Component Feasibility

### STT
| Option | Feasible? | Reason |
|--------|-----------|--------|
| Google Web Speech API | ✅ Yes | Current, keyless, works |
| faster-whisper | ❌ No | Needs Rust (tokenizers) |
| openai-whisper | ❌ No | Needs numba (Rust) |
| Vosk | ❌ No | Only Python 3.7-3.8 wheels |
| Whisper.cpp | ❌ No | Can't compile (shell blocks toolchain) |

### Speaker Diarization
| Option | Feasible? | Reason |
|--------|-----------|--------|
| pyannote.audio | ❌ No | Needs HuggingFace token + 1GB model |
| speechbrain | ❌ No | Heavy, needs PyTorch (available) but complex |
| Energy-based VAD + clustering | ⚠️ Partial | Lightweight but low accuracy |
| Simple pitch-based gender detection | ✅ Yes | Can distinguish male/female |

### Source Separation
| Option | Feasible? | Reason |
|--------|-----------|--------|
| Demucs | ❌ No | Needs sphn (Rust) |
| Spleeter | ❌ No | Needs TensorFlow (heavy) |
| FFmpeg spectral subtraction | ⚠️ Partial | Basic, low quality |
| Simple volume reduction | ✅ Yes | Current approach (15% volume) |

### Voice Cloning
| Option | Feasible? | Reason |
|--------|-----------|--------|
| OmniVoice (Persian) | ❌ No | 15GB, GPU, 16GB RAM |
| F5-TTS (Persian) | ❌ No | 2GB+, GPU |
| Chatterbox | ❌ No | No Persian support |
| XTTS-v2 | ❌ No | Needs GPU, Coqui CPML license |
| Edge-TTS (prebuilt) | ✅ Yes | 2 Persian voices, free, keyless |

### Translation
| Option | Feasible? | Reason |
|--------|-----------|--------|
| MyMemory | ✅ Yes | Free, keyless, 5000 chars/day |
| Google Translate (scrape) | ❌ No | Rate limited (429) |
| Argos Translate | ❌ No | No Persian package |
| NLLB | ❌ No | 2GB+, non-commercial license |

### Timing/Alignment
| Option | Feasible? | Reason |
|--------|-----------|--------|
| FFmpeg atempo (per-segment) | ✅ Yes | Current, works |
| Forced alignment (aeneas) | ⚠️ Partial | Needs eSpeak, complex |
| Word-level (Whisper) | ❌ No | No STT with word timestamps |

---

## Recommended Architecture (Feasible on Android/Termux)

```
Video
↓
Audio Extraction (FFmpeg)
↓
Simple VAD (energy-based speech detection)
↓
Gender Detection (pitch analysis)
↓
Google Web Speech API (STT, chunked)
↓
MyMemory (EN→FA translation)
↓
Edge-TTS (Persian, voice by gender)
↓
Per-segment timing (FFmpeg atempo)
↓
Audio mixing (original 15% + Persian TTS)
↓
Final MP4 (FFmpeg)
```

### Improvements Over Current Pipeline
1. Per-segment timing instead of global atempo
2. Gender-based voice selection (male/female Edge-TTS)
3. Pronunciation dictionary support
4. Better audio normalization
5. Context-aware translation (longer chunks)

### NOT Feasible (Requires desktop/cloud)
1. True voice cloning (needs GPU + large models)
2. Speaker diarization (needs pyannote + HuggingFace token)
3. Source separation (needs Demucs + sphn/Rust)
4. Word-level timestamps (needs Whisper)
5. Prosody transfer (needs specialized models)

---

## License Summary

| Component | License | Commercial OK? |
|-----------|---------|----------------|
| Edge-TTS | MIT | ✅ Yes |
| FFmpeg | LGPL/GPL | ✅ Yes (respect build flags) |
| yt-dlp | Unlicense | ✅ Yes |
| MyMemory | Free tier | ✅ Yes (5000 chars/day) |
| Google Web Speech | Unofficial | ⚠️ No guarantee |
| Demucs | MIT | ✅ Yes (but not usable) |
| pyannote | MIT | ✅ Yes (but needs token) |

---

## Conclusion

The current pipeline (Google STT → MyMemory → Edge-TTS → FFmpeg) is the best feasible solution on Android/Termux without API keys. It produces "voice-over" quality, not true "dubbing" quality.

To achieve true multi-speaker AI dubbing with voice cloning, you would need:
- A desktop/server with GPU
- API keys for cloud services (ElevenLabs, Azure, etc.)
- Or acceptance of large local models (10GB+) with GPU inference

**The system is NOT production-ready for true dubbing. It is a functional voice-over system.**
"
