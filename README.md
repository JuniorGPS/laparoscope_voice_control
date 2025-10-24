# Laparoscope Voice Control Project

This is a Python application to control a laparoscope holder robot using voice commands with the Vosk speech recognition engine.

## Setup Instructions

1.  **Clone Repository:**

    ```bash
    git clone [your-repo-link-here]
    cd Software
    ```

2.  **Install Dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3.  **DOWNLOAD THE VOSK MODEL (IMPORTANT):**

    - This repository does **not** include the speech model.
    - Download the model (e.g., `vosk-model-small-en-us-0.15`) from: [https://alphacephei.com/vosk/models](https://alphacephei.com/vosk/models)
    - Create a folder named `models/` in this project's root directory.
    - Unzip the model into that folder. The final path must be: `Software/models/vosk-model-small-en-us-0.15/`

4.  **Run the Application:**
    ```bash
    python -m voice_control.main
    ```
