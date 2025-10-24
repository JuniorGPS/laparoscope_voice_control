# laparoscope_voice_control/config.py
import os

# --- Paths ---
# Get the absolute path of the directory this file is in
# e.g., .../FinalProjectSoftware/laparoscope_voice_control
_BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Go up one level (to FinalProjectSoftware) and then into the 'models' folder
MODEL_PATH = os.path.join(_BASE_DIR, "..", "models", "vosk-model-small-en-us-0.15")

# --- Audio Settings ---
SAMPLE_RATE = 16000
CHUNK = 4096

# --- Voice Command Settings ---
WAKE_WORD = "hey camera"
COMMANDS = {
    "move left": "robot move left",
    "move right": "robot move right",
    "move up": "robot move up",
    "move down": "robot move down",
}