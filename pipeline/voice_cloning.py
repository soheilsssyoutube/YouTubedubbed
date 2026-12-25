"""Voice cloning backend abstraction."""

import os
import time

class VoiceCloner:
    """Abstract voice cloning backend."""
    
    def __init__(self, backend_name="omnivoice"):
        self.backend_name = backend_name
        self.model = None
    
    def load(self):
        raise NotImplementedError
    
    def clone(self, text, lang, ref_audio, ref_text):
        raise NotImplementedError
    
    def is_available(self):
        raise NotImplementedError


class OmniVoiceBackend(VoiceCloner):
    """OmniVoice voice cloning backend."""
    
    def __init__(self):
        super().__init__("omnivoice")
        self.client = None
        self.local_model = None
        self.use_local = False
    
    def load(self):
        # Try local first
        try:
            from omnivoice import OmniVoice
            self.local_model = OmniVoice.from_pretrained('k2-fsa/OmniVoice')
            self.local_model.to('cuda')
            self.use_local = True
            print("OmniVoice loaded locally on GPU")
            return True
        except Exception as e:
            print(f"Local OmniVoice failed: {e}")
        
        # Fallback to HF Space
        try:
            from gradio_client import Client
            self.client = Client('k2-fsa/OmniVoice')
            self.use_local = False
            print("OmniVoice loaded via HF Space")
            return True
        except Exception as e:
            print(f"HF Space OmniVoice failed: {e}")
            return False
    
    def clone(self, text, lang, ref_audio, ref_text):
        if self.use_local:
            audio = self.local_model.generate(text=text, lang=lang, ref_audio=ref_audio, ref_text=ref_text)
            import soundfile as sf
            out_path = f"/tmp/clone_{int(time.time())}.wav"
            sf.write(out_path, audio, 24000)
            return out_path
        else:
            result = self.client.predict(
                text=text, lang=lang, ref_aud=ref_audio,
                ref_text=ref_text, instruct='', ns=32, gs=2.0,
                dn=True, sp=1.0, du=0, pp=True, po=True,
                api_name='/_clone_fn'
            )
            src = result[0] if isinstance(result, tuple) else result
            import shutil
            out_path = f"/tmp/clone_{int(time.time())}.wav"
            shutil.copy2(src, out_path)
            return out_path
    
    def is_available(self):
        return self.local_model is not None or self.client is not None


def get_voice_cloner(backend="omnivoice"):
    if backend == "omnivoice":
        return OmniVoiceBackend()
    raise ValueError(f"Unknown backend: {backend}")
"
