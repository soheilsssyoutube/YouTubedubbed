# YouTube-to-Persian Dubbing Workflow — Research & Setup Report

## Date: 2026-12-25

## 1. Research: 3 Viable Solutions Compared

### Solution A: heyncth/youtube-auto-dub (CHOSEN)
- **GitHub:** https://github.com/heyncth/youtube-auto-dub
- **License:** MIT
- **Stars:** ~311
- **Approach:** YouTube URL → Whisper ASR → Google Translate → Edge-TTS/Qwen3-TTS → FFmpeg mix/render
- **Persian support:** ✅ Edge-TTS voices (fa-IR-DilaraNeural, fa-IR-FaridNeural), Google Translate supports Persian
- **Voice cloning:** ✅ Via Qwen3-TTS (`--voice-clone` flag) — but requires GPU and heavy models
- **Background music:** ✅ `--bg-music` flag
- **Android/Termux:** ✅ Python 3.10+, no heavy local models needed with Edge-TTS default
- **Free:** ✅ All components free (Edge-TTS free, Google Translate free via RPC)
- **Dependencies installed:** ✅ yt-dlp, ffmpeg, edge-tts, numpy, scipy, torch, rich, httpx, beautifulsoup4

### Solution B: FaramarzKowsari/gemini-youtube-dubber
- **GitHub:** https://github.com/FaramarzKowsari/gemini-youtube-dubber
- **License:** MIT
- **Approach:** YouTube URL → Gemini API (transcription + translation + TTS) → FFmpeg
- **Persian support:** ✅ Specifically designed for Persian (default target language)
- **Voice cloning:** ❌ Uses prebuilt Gemini voices (no cloning)
- **Background music:** ✅ FFmpeg-based
- **Android/Termux:** ⚠️ Needs google-genai SDK which requires Rust (pydantic-core) — not available on Termux without compiler
- **Free:** ✅ Gemini API free tier
- **Limitation:** No voice cloning; Google SDK can't install on Termux

### Solution C: mazzasaverio/youtube-auto-dub (v0.2)
- **GitHub:** https://github.com/mazzasaverio/youtube-auto-dub
- **License:** MIT
- **Approach:** YouTube URL → faster-whisper → Argos/NLLB → Chatterbox/XTTS → FFmpeg
- **Persian support:** ❌ Chatterbox doesn't support Persian; Argos Translate doesn't support Persian
- **Voice cloning:** ✅ Chatterbox (but no Persian support)
- **Background music:** ✅ Demucs-based separation
- **Android/Termux:** ❌ Heavy models (faster-whisper + Chatterbox ~4GB+), needs tokenizers (Rust)
- **Free:** ✅ Default stack fully permissive
- **Limitation:** No Persian support in TTS or translation

## 2. Chosen Solution: heyncth/youtube-auto-dub

**Rationale:**
- Only solution with both Persian language support AND voice cloning capability
- Edge-TTS provides free Persian voices (no API key needed)
- Google Translate handles Persian translation (free via RPC)
- Can run on Android/Termux with lightweight dependencies
- `--bg-music` preserves background audio
- `--voice-clone` enables Qwen3-TTS voice cloning (requires GPU, optional)
- MIT license, fully free
- CLI interface suitable for mobile terminal use

## 3. Installed Tools & Configuration

### System tools:
- **ffmpeg** 9.1 (installed via pkg)
- **yt-dlp** 2026.12.12 (installed via pip)
- **Python** 3.14.11
- **Node.js** v26.15.1
- **Git** 2.98.0
- **Bash** 5.3.20

### Python packages installed:
- edge-tts 7.4.2 (Persian TTS)
- yt-dlp 2026.12.12 (YouTube download)
- numpy 2.5.5 (pre-built via pkg)
- scipy 1.18.1 (pre-built via pkg, replaces soundfile)
- torch 2.15.0 (pre-built via pkg)
- ctranslate2 4.9.5 (pre-built via pkg)
- rich 15.0.0 (CLI UI)
- httpx 0.29.0 (HTTP client)
- beautifulsoup4 4.15.0 (HTML parsing)
- pytest 9.2.0 + pytest-asyncio 1.5.0 (testing)

### Repository:
- Cloned to: `dubbing-workspace/youtube-auto-dub/`
- Modified: Replaced `soundfile` with `scipy.io.wavfile` (soundfile requires C compiler not available on Termux)
- Tests: 21/21 passing
- CLI verified working

### Modifications made:
1. `youtube_auto_dub/audio.py`: Replaced `import soundfile as sf` with `from scipy.io import wavfile`
2. `youtube_auto_dub/voice.py`: Same replacement
3. `tests/test_audio.py`: Updated `audio.sf` references to `audio.wavfile`

## 4. Known Limitations on Android/Termux

1. **Transcription (Whisper):** faster-whisper cannot be installed (requires tokenizers which needs Rust compiler). The repo's transcription will fail. Workaround: Use a cloud transcription API (OpenAI Whisper API, Google Speech-to-Text, or Gemini REST API) instead of local Whisper.

2. **Voice cloning (Qwen3-TTS):** Requires GPU and heavy models (~2GB+). May not work on mobile. The default Edge-TTS uses prebuilt Persian voices (not voice cloning).

3. **Voice cloning for Persian:** The only open-source Persian voice cloning (Ahmadreza-Merikh/voice-cloning using OmniVoice) requires ~15GB disk, 16GB RAM, and GPU. Not feasible on Android.

4. **Cloud voice cloning:** ElevenLabs supports Persian voice cloning but requires a paid plan ($5/month). Azure Custom Neural Voice requires approval.

## 5. Complete Workflow (when running)

```bash
cd dubbing-workspace/youtube-auto-dub

# Basic dubbing to Persian (female voice, with background music)
python main.py "https://youtube.com/watch?v=VIDEO_ID" \
  -l fa \
  --bg-music \
  -e edge \
  -g female \
  -m both \
  --model tiny \
  -o ./output

# Male voice
python main.py "https://youtube.com/watch?v=VIDEO_ID" \
  -l fa \
  --bg-music \
  -e edge \
  -g male \
  -m both \
  --model tiny \
  -o ./output

# Output: output/Output_both_fa_VIDEO_ID.mp4
```

### Pipeline steps:
1. **Download** — yt-dlp downloads video + audio
2. **Transcribe** — Whisper ASR (⚠️ needs cloud API on Termux)
3. **Chunk** — Groups into natural speech segments (≤10s, ≤84 chars)
4. **Translate** — Google Translate (free, supports Persian)
5. **TTS** — Edge-TTS with Persian voices (fa-IR-DilaraNeural / fa-IR-FaridNeural)
6. **Mix** — Tempo-aligned TTS overlaid with optional background music
7. **Render** — FFmpeg produces final MP4 with burned subtitles

## 6. Voice Cloning Enhancement (Future)

For true voice cloning (preserving speaker identity), consider:
- **Cloud:** ElevenLabs Instant Voice Cloning (paid, supports Persian)
- **Local (desktop):** Ahmadreza-Merikh/voice-cloning (OmniVoice adapted for Persian)
- **Hybrid:** Use the dubbing pipeline for transcription/translation/sync, then replace TTS with cloned voice from a desktop machine

## 7. Verification Summary

| Component | Status | Test |
|-----------|--------|------|
| ffmpeg | ✅ Working | `ffmpeg -version` → 9.1 |
| yt-dlp | ✅ Working | `yt-dlp --version` → 2026.12.12 |
| Edge-TTS Persian | ✅ Working | Generated `fa-IR-DilaraNeural` audio successfully |
| Python imports | ✅ Working | `import youtube_auto_dub.audio/voice` → OK |
| Unit tests | ✅ 21/21 passed | `pytest tests/` → 21 passed |
| CLI | ✅ Working | `python main.py --help` → shows usage |
| Language map | ✅ Persian supported | `fa` → fa-IR with male/female voices |
| Google Translate | ⚠️ Untested | Needs network test |
| Transcription | ❌ Not available | faster-whisper can't install on Termux |
| Voice cloning | ❌ Not available | Qwen3-TTS needs GPU + heavy models |

## 8. Next Steps (when ready to dub a real video)

1. Set up a cloud transcription API (OpenAI Whisper API or Gemini REST API) to replace local Whisper
2. Test the full pipeline with a short YouTube video
3. For voice cloning, use a cloud service or desktop machine
4. Consider contributing the Termux compatibility fixes back to the upstream repo
"
