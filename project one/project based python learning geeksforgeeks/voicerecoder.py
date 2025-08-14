import sounddevice as sd
import numpy as np
import wavio as wv

def record_audio(filename, duration=10, sample_rate=44100):
    print("Quarring devices...")
    print(sd.query_devices())
    print(f"Recording for {duration}seconds...")
    audio_device = sd.rec(int(duration*sample_rate), samplerate=sample_rate, channels=2)
    sd.wait()
    wv.write(filename, audio_device, sample_rate, sampwidth=2)
    print(f"Audio saved to {filename}")

if __name__=="__main__":
    try:
        record_audio("test.wav")
    except Exception as e:
        print(f"An error occured{e}")


