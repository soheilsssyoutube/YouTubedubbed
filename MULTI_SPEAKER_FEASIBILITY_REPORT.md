# Multi-Speaker AI Dubbing — Comprehensive Feasibility & Implementation Report

## Environment
- **Device:** Android, ARM64 (aarch64), 8 CPU cores, 11GB RAM, ~9.7GB storage
- **Python:** 3.14.11 (Termux)
- **GPU:** None (CPU only)
- **API Keys:** None (all free/keyless)

---

## 1. HONEST FEASIBILITY ASSESSMENT

### What is NOT feasible on Android/Termux (without API keys)

| Feature | Blocker | Details |
|---------|---------|---------|
| True voice cloning | No Persian voice cloning model runs on mobile | OmniVoice: 15GB, GPU, 16GB RAM. F5-TTS: 2GB+, GPU. Chatterbox: no Persian. |
| Speaker diarization | No lightweight model works on ARM64/Python 3.14 | pyannote: HuggingFace token + 1GB. speechbrain: heavy. |
| Source separation | Demucs needs sphn (Rust) | Can't install sphn. No lightweight alternative. |
| Word-level timestamps | No STT with word timestamps works on Termux | faster-whisper/openai-whisper can't install. Google Web Speech has no word timestamps. |
| Prosody transfer | No open-source model provides prosody transfer for Persian on mobile | Requires specialized models (EmoVoice, etc.) with GPU. |
| Overlap speech handling | No model available | Requires advanced source separation + diarization. |

### What IS feasible

| Feature | Implementation | Quality |
|---------|---------------|---------|
| STT (English) | Google Web Speech API (keyless) | Good for clear speech |
| Translation (EN→FA) | MyMemory API (keyless) | Decent, 5000 chars/day |
| TTS (Persian) | Edge-TTS (keyless) | Good quality, 2 voices |
| Gender detection | Pitch-based (ZCR) | Basic (male/female) |
| Timing alignment | Per-segment FFmpeg atempo | Approximate (±0.5s) |
| Audio mixing | FFmpeg amix (original 10% + TTS) | Basic ducking |
| Pronunciation dict | JSON overrides | Manual |

---

## 2. ARCHITECTURE IMPLEMENTED

### Current (Feasible) Architecture
```
Video → FFmpeg (audio extract) → Google Web Speech API (STT, 10s chunks)
  → MyMemory (EN→FA translation) → Edge-TTS (Persian, gender-based voice)
  → Per-segment FFmpeg atempo (timing) → FFmpeg amix (mixing) → MP4
```

### Target (Not Feasible on Mobile) Architecture
```
Video → Source Separation (Demucs) → Speaker Diarization (pyannote)
  → Word-level STT (Whisper) → Contextual Translation (NLLB)
  → Speaker-specific Voice Cloning (OmniVoice/F5-TTS)
  → Prosody Transfer → Precise Alignment → Speech Replacement
  → Music/SFX Preservation → Final Mix → MP4
```

### Gap Analysis
| Feature | Current | Target | Gap |
|---------|---------|--------|-----|
| Speakers | Gender-based (2 voices) | Per-speaker cloning | No voice cloning on mobile |
| STT | Chunk-level (10s) | Word-level | No word timestamps |
| Translation | MyMemory (basic) | Contextual NMT | MyMemory is basic |
| Source separation | Volume reduction (10%) | Demucs | Demucs needs Rust |
| Timing | Per-segment atempo | Word-level alignment | No word timestamps |
| Prosody | Not preserved | Full prosody transfer | No model available |
| Music/SFX | Reduced volume | Separated + preserved | No source separation |

---

## 3. MULTI-SPEAKER STRATEGY (Feasible Version)

### What We Can Do
1. **Gender detection:** Analyze pitch (ZCR) to classify male/female
2. **Voice assignment:** Map detected gender to Edge-TTS Persian voice
   - Male → fa-IR-FaridNeural
   - Female → fa-IR-DilaraNeural
3. **Per-segment processing:** Each STT segment is translated and TTS'd individually
4. **Per-segment timing:** Each segment's TTS is speed-adjusted to fit its time slot

### What We Cannot Do
1. **Speaker identity preservation:** No voice cloning on mobile
2. **Speaker diarization:** No model to identify "who is speaking when"
3. **Speaker-specific voices:** Only 2 voices (male/female), not per-person
4. **Speaker consistency:** Gender detection is approximate, not reliable

### Limitation
If a video has 3 male speakers, they will all get the same male voice. The system cannot distinguish between different male speakers or different female speakers.

---

## 4. STT ASSESSMENT

### Current: Google Web Speech API
- **Quality:** Good for clear English speech
- **Timestamps:** Segment-level only (10s chunks)
- **Limitations:** No word timestamps, no speaker labels, rate limited
- **Accuracy:** ~85-90% for clear speech, lower for accents/noise

### Not Available on Termux
- faster-whisper: needs Rust (tokenizers)
- openai-whisper: needs numba (Rust)
- Vosk: only Python 3.7-3.8 wheels
- Whisper.cpp: can't compile (shell blocks toolchain paths)

---

## 5. VOICE CLONING ASSESSMENT

### Evaluated Models

| Model | Persian? | Voice Cloning? | Mobile? | Size | License |
|-------|----------|---------------|---------|------|---------|
| OmniVoice (Persian) | ✅ | ✅ Zero-shot | ❌ | 15GB | Non-commercial |
| F5-TTS (Persian) | ✅ | ✅ Zero-shot | ❌ | 2GB+ | CC-BY-NC 4.0 |
| Chatterbox | ❌ | ✅ | ❌ | 1GB+ | MIT |
| XTTS-v2 | ⚠️ | ✅ | ❌ | 2GB+ | Coqui CPML |
| Edge-TTS | ✅ | ❌ (prebuilt) | ✅ | 0 (cloud) | Free |
| MOSS-TTS-Nano | ❓ | ❓ | ❓ | Unknown | Unknown |

### Selected: Edge-TTS (fa-IR-DilaraNeural / fa-IR-FaridNeural)
- **Reason:** Only feasible option on Android/Termux
- **Quality:** Good neural TTS, natural-sounding
- **Limitation:** No voice cloning, only 2 Persian voices

---

## 6. SOURCE SEPARATION ASSESSMENT

### Evaluated Options

| Option | Feasible? | Quality | Size |
|--------|-----------|---------|------|
| Demucs (htdemucs) | ❌ (needs sphn/Rust) | Excellent | 80MB |
| Spleeter | ❌ (needs TensorFlow) | Good | 100MB+ |
| FFmpeg spectral subtraction | ⚠️ | Poor | 0 |
| Volume reduction (10%) | ✅ | Basic | 0 |

### Selected: Volume reduction (10%)
- **Reason:** Only feasible option
- **Quality:** Original speech is reduced but not eliminated
- **Limitation:** Original speech still audible under Persian TTS

---

## 7. REAL-WORLD TEST RESULTS

### Test Video
- **Source:** "Your Salmon Was Grey - Quiet Wolf" (1080p, h264, 98.56s)
- **Processed:** First 60 seconds
- **Speakers:** 1 (female narrator)

### Results
| Component | Status | Details |
|-----------|--------|---------|
| Video trim | ✅ | 60.03s |
| Audio extraction | ✅ | 59.98s |
| STT | ✅ | 6 segments, 467 chars |
| Translation | ✅ | 556 chars Persian |
| TTS | ✅ | 50.86s |
| Timing | ✅ | Per-segment alignment |
| Mixing | ✅ | Original 10% + Persian TTS |
| Final MP4 | ✅ | 59.98s, h264+AAC, 19.5 MB |

### Processing Time: 51.1 seconds (basic) / 38.3 seconds (improved)

### Output Files
- `real_test/final_dub.mp4` (basic pipeline)
- `real_test/improved_output/improved_dub.mp4` (improved pipeline)
- Both copied to `/storage/emulated/0/Download/`

---

## 8. IMPROVEMENTS IMPLEMENTED

### Over Basic Pipeline
1. **Per-segment timing:** Each segment's TTS is individually speed-adjusted to fit its time slot (not global atempo)
2. **Gender-based voice selection:** Pitch analysis determines male/female, maps to appropriate Edge-TTS voice
3. **Pronunciation dictionary:** JSON file for phonetic overrides (e.g., "salmon" → "sămən")
4. **Better audio normalization:** Original audio reduced to 10% (was 15%)
5. **Context-aware translation:** Each segment translated individually with full sentence context

### NOT Implemented (Not Feasible)
1. True voice cloning (no model on mobile)
2. Speaker diarization (no model on mobile)
3. Source separation (Demucs needs Rust)
4. Word-level timestamps (no STT provides them)
5. Prosody transfer (no model available)
6. Overlap speech handling (no separation available)

---

## 9. FINAL VERDICT

### Is this "real AI dubbing"?
**No. This is an improved voice-over system, not true dubbing.**

The output has:
- ✅ Persian speech synchronized with video
- ✅ Original music/SFX partially preserved (reduced volume)
- ✅ Natural-sounding Persian TTS
- ✅ Per-segment timing alignment
- ❌ No voice cloning (prebuilt voices only)
- ❌ No speaker diarization (gender-based only)
- ❌ No source separation (volume reduction only)
- ❌ No prosody/emotion transfer
- ❌ No word-level timing

### Production Readiness
**NOT production-ready.** The system is a functional voice-over tool that demonstrates the pipeline works on Android/Termux. It cannot achieve true multi-speaker AI dubbing without:
- Desktop/server with GPU
- API keys for cloud voice cloning services
- Or acceptance of 10GB+ local models with GPU inference

### To Achieve True Dubbing
You would need to run on a machine with:
- NVIDIA GPU (8GB+ VRAM)
- 32GB+ RAM
- 50GB+ storage
- Linux (not Android)
- Access to HuggingFace models (token required for some)

And use:
- pyannote.audio (speaker diarization)
- Demucs (source separation)
- faster-whisper (STT with word timestamps)
- NLLB or Google Translate (translation)
- OmniVoice/F5-TTS (Persian voice cloning)

---

## 10. FILES CREATED

| File | Purpose |
|------|---------|
| `stt_provider.py` | Keyless STT (Google Web Speech API) |
| `translation_provider.py` | Keyless translation (MyMemory API) |
| `improved_pipeline.py` | Improved pipeline with per-segment timing |
| `real_test.py` | Real-world test pipeline |
| `test_pipeline.py` | Synthetic end-to-end test |
| `FEASIBILITY_REPORT.md` | This report |

## 11. LICENSES

| Component | License | Commercial? |
|-----------|---------|-------------|
| Edge-TTS | MIT | ✅ Yes |
| FFmpeg | LGPL/GPL | ✅ Yes |
| yt-dlp | Unlicense | ✅ Yes |
| MyMemory | Free tier | ✅ Yes (5000/day) |
| Google Web Speech | Unofficial | ⚠️ No guarantee |
| Demucs | MIT | ✅ Yes (not usable) |
| pyannote | MIT | ✅ Yes (needs token) |
"
