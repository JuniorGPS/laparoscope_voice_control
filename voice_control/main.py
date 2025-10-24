# laparoscope_voice_control/main.py
from . import config
from .voice_listener import VoiceListener
from .robot_controller import RobotController

def main():
    """
    Runs the main state-based voice command loop.
    1. Waits for a wake word.
    2. Listens for a single command.
    3. Executes the command and returns to waiting.
    """
    
    # --- Initialization ---
    try:
        listener = VoiceListener()
    except Exception as e:
        print(f"Failed to initialize VoiceListener: {e}")
        return  # Exit if we can't listen
        
    robot = RobotController()
    
    # --- State Machine ---
    current_state = "WAITING"
    print(f"\nListening for wake word: '{config.WAKE_WORD}'... (Press Ctrl+C to stop)")

    try:
        while True:
            # The listener will block here until it has a full phrase
            text = listener.listen_for_phrase()
            
            # Skip if recognition is empty
            if not text:
                continue

            # --- State Machine Logic ---
            if current_state == "WAITING":
                if text == config.WAKE_WORD:
                    print(f"\nWake word '{config.WAKE_WORD}' detected.")
                    print("Camera is listening for a command...")
                    current_state = "LISTENING"
            
            elif current_state == "LISTENING":
                print(f"Command received: '{text}'")
                
                # Check if the command is valid and execute
                if text in config.COMMANDS:
                    robot.execute_command(text)
                else:
                    print("Invalid command.")
                
                # Always return to the WAITING state
                print(f"\nListening for wake word: '{config.WAKE_WORD}'...")
                current_state = "WAITING"

    except KeyboardInterrupt:
        print("\nStopping...")
    finally:
        # --- Cleanup ---
        listener.cleanup()
        robot.shutdown()
        print("Exited cleanly.")

if __name__ == "__main__":
    main()