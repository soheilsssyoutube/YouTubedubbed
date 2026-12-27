"""Voice cloning backend (OmniVoice, local GPU only).

Matches the API of the released package `omnivoice==0.2.1`:
  OmniVoice.from_pretrained(id, device_map=..., dtype=...)
  model.create_voice_clone_prompt(ref_audio_path, ref_text)
  model.generate(text=..., language=..., voice_clone_prompt=..., num_step=..., duration=...)

There is intentionally NO remote/HF-Space fallback: the project rule is that the
cloned voice must come from the real OmniVoice model running on the local GPU.
"""

import os
import time

import numpy as np
import soundfile as sf

OMNIVOICE_MODEL_ID = "k2-fsa/OmniVoice"
OUTPUT_SR = 24000


class VoiceCloner:
    """Abstract voice cloning backend."""

    def __init__(self, backend_name="omnivoice"):
        self.backend_name = backend_name
        self.model = None

    def load(self):
        raise NotImplementedError

    def make_prompt(self, ref_audio, ref_text):
        raise NotImplementedError

    def clone(self, text, lang, prompt, duration=None, num_step=32):
        raise NotImplementedError

    def is_available(self):
        raise NotImplementedError


class OmniVoiceBackend(VoiceCloner):
    """Local OmniVoice backend (requires CUDA GPU)."""

    def __init__(self):
        super().__init__("omnivoice")

    def load(self):
        import torch
        if not torch.cuda.is_available():
            raise RuntimeError("OmniVoice requires a CUDA GPU (Colab: Runtime -> T4 GPU).")
        from omnivoice import OmniVoice
        self.model = OmniVoice.from_pretrained(
            OMNIVOICE_MODEL_ID, device_map="cuda:0", dtype=torch.float16
        )
        print("OmniVoice loaded locally on GPU")
        return True

    def make_prompt(self, ref_audio, ref_text):
        if self.model is None:
            raise RuntimeError("OmniVoice is not loaded; call load() first.")
        # ref_text must be the exact transcript of ref_audio.
        return self.model.create_voice_clone_prompt(ref_audio, ref_text)

    def clone(self, text, lang, prompt, duration=None, num_step=32):
        if self.model is None:
            raise RuntimeError("OmniVoice is not loaded; call load() first.")
        audio_list = self.model.generate(
            text=text,
            language=lang,
            voice_clone_prompt=prompt,
            num_step=num_step,
            duration=duration,
        )
        if not audio_list or not isinstance(audio_list[0], np.ndarray):
            raise RuntimeError("OmniVoice returned invalid audio.")
        out_path = f"/tmp/clone_{int(time.time() * 1000)}.wav"
        sf.write(out_path, audio_list[0], OUTPUT_SR)
        return out_path

    def is_available(self):
        return self.model is not None


def get_voice_cloner(backend="omnivoice"):
    if backend == "omnivoice":
        return OmniVoiceBackend()
    raise ValueError(f"Unknown backend: {backend}")
