import subprocess
import tempfile
import os

PIPER = "/home/saketh/piper/piper"
MODEL = "/home/saketh/piper/voices/en_US-lessac-medium.onnx"

def speak(text):
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        wav_file = f.name

    subprocess.run(
        [
            PIPER,
            "--model", MODEL,
            "--output_file", wav_file
        ],
        input=text.encode(),
        check=True
    )

    subprocess.run([
        "ffplay",
        "-nodisp",
        "-autoexit",
        "-loglevel",
        "quiet",
        wav_file
    ])

    os.remove(wav_file)
