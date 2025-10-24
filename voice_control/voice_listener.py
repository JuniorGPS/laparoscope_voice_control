# laparoscope_voice_control/voice_listener.py
import json
import pyaudio
from vosk import Model, KaldiRecognizer
from . import config  # Import from our own package

class VoiceListener:
    def __init__(self):
        """
        Initializes the Vosk model, KaldiRecognizer, and PyAudio stream.
        """
        print("Initializing Vosk Speech Recognition...")
        try:
            self.model = Model(config.MODEL_PATH)
        except Exception as e:
            print(f"Error loading model from {config.MODEL_PATH}")
            print("Please check config.py and ensure the model path is correct.")
            print(f"Error details: {e}")
            raise  # Stop the program if the model can't load

        self.rec = KaldiRecognizer(self.model, config.SAMPLE_RATE)
        self.audio = pyaudio.PyAudio()
        self.stream = self.audio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=config.SAMPLE_RATE,
            input=True,
            frames_per_buffer=config.CHUNK
        )
        self.stream.start_stream()
        print("Audio stream started.")

    def listen_for_phrase(self):
        """
        Listens to the audio stream until a full phrase is recognized.
        Returns the recognized text (or an empty string).
        """
        while True:
            data = self.stream.read(config.CHUNK, exception_on_overflow=False)
            if self.rec.AcceptWaveform(data):
                result = json.loads(self.rec.Result())
                text = result.get("text", "")
                return text  # Return the recognized phrase

    def cleanup(self):
        """
        Stops and closes the audio stream and terminates PyAudio.
        """
        print("Stopping audio stream...")
        self.stream.stop_stream()
        self.stream.close()
        self.audio.terminate()