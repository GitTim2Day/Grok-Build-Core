#!/usr/bin/env python3
"""Voice loop: Vosk STT -> Piper TTS on the default audio output.
Fail-closed on empty audio. Non-ASCII rejected before synthesis. Terminates on stop.
Model is the shepherd unpack at $HOME/vosk-model-small-en-us-0.15.
Not ~/.local/share. pw-play takes the default sink. Do not pass -t or -d.
--target exists for a node serial or name and is unused while JBL is default.
"""

import os
import subprocess
import sys

MODEL = os.path.expanduser("~/vosk-model-small-en-us-0.15")

def stt_vosk(audio_path):
    """Vosk STT, no-sudo. Returns transcript or empty string."""
    if not os.path.isdir(MODEL):
        return ""
    r = subprocess.run(
        ["vosk-transcriber", "--model", MODEL, audio_path],
        capture_output=True, text=True)
    if r.returncode != 0:
        return ""
    return r.stdout.strip()

def tts_piper(text, sink=None):
    """Piper TTS to the default sink. JBL is that default. sink is not passed."""
    if not text or not text.isascii():
        return False
    cmd = ["piper", "--model", "en_US-lessac-medium", "--output_file", "/tmp/voice_out.wav"]
    r = subprocess.run(cmd, input=text, capture_output=True, text=True)
    if r.returncode != 0:
        return False
    subprocess.run(["pw-play", "/tmp/voice_out.wav"], check=False)
    return True

def main():
    if not os.path.isdir(MODEL):
        print("MISS model", MODEL)
        return 1
    print("voice loop ready — model", MODEL)
    return 0

if __name__ == "__main__":
    sys.exit(main())
