# laparoscope_voice_control/robot_controller.py
from . import config  # Import from our own package

class RobotController:
    def __init__(self):
        """
        Initialize the connection to the robot hardware.
        (e.g., open a serial port)
        """
        print("Robot Controller initialized (simulation mode).")
        # Example: self.serial_port = serial.Serial('/dev/ttyUSB0', 9600)
    
    def execute_command(self, recognized_text):
        """
        Takes the raw recognized text, finds the matching robot action,
        and sends it to the hardware.
        """
        if recognized_text in config.COMMANDS:
            action = config.COMMANDS[recognized_text]
            print(f"Executing Action: {action}")
            # --- ADD YOUR HARDWARE CODE HERE ---
            # Example: self.serial_port.write(action.encode())
        else:
            print(f"Invalid command: '{recognized_text}' has no action.")
            
    def shutdown(self):
        """
        Safely close the connection to the robot.
        """
        print("Robot Controller shutting down.")
        # Example: self.serial_port.close()