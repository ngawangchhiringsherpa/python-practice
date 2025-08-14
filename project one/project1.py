import sounddevice
import numpy as np
import wavio as wv

def record_audio(filename, duration=10, sample_rate=44100):
    """
    Records audio from the microphone and saves it to a WAV file.

    Parameters:
    filename (str): The name of the file to save the recorded audio.
    duration (int): Duration of the recording in seconds. Default is 5 seconds.
    sample_rate (int): Sample rate for recording. Default is 44100 Hz.
    """
    print("Querying devices...")
    print(sounddevice.query_devices())
    print(f"Recording for {duration} seconds...")
    audio_data = sounddevice.rec(int(duration * sample_rate), samplerate=sample_rate, channels=2, dtype='int16')
    sounddevice.wait()  # Wait until recording is finished
    wv.write(filename, audio_data, sample_rate, sampwidth=2)
    print(f"Audio saved to {filename}")

if __name__ == "__main__":
    try:
        record_audio("output.wav")
    except Exception as e:
        print(f"An error occurred: {e}")