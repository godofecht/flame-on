import math
import pathlib
import struct
import subprocess
import sys
import tempfile
import wave

def run(*args):
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

def main():
    encoder = str(pathlib.Path(sys.argv[1]).resolve())
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        for rate in (44100, 48000):
            for channels in (1, 2):
                source = root / "input.wav"
                with wave.open(str(source), "wb") as w:
                    w.setparams((channels, 2, rate, 0, "NONE", "not compressed"))
                    pcm = bytearray()
                    for i in range(rate * 2):
                        for c in range(channels):
                            x = int(12000 * math.sin(2 * math.pi * (440 + 220*c) * i / rate))
                            pcm.extend(struct.pack("<h", x))
                    w.writeframes(pcm)
                for bitrate in (64, 80, 128):
                    output = root / "output.mp3"
                    run(encoder, "--cbr", "-b", str(bitrate), str(source), str(output))
                    assert output.stat().st_size > 0
                    run("ffmpeg", "-v", "error", "-xerror", "-i", str(output), "-f", "null", "-")
                    print(rate, channels, bitrate, "decode passed")
if __name__ == "__main__":
    main()
