import sys
from PyQt6.QtWidgets import QApplication
from controller.reminder_controller import ReminderController

def main():
    # 1. Start the application engine
    app = QApplication(sys.argv)
    
    # 2. Prevent the app from closing when the window is hidden
    app.setQuitOnLastWindowClosed(False)
    
    # 3. Create the "Brain" of our app (we will build this in Step 4)
    controller = ReminderController()
    
    # 4. Keep the application running in a loop until we force it to close
    sys.exit(app.exec())

if __name__ == "__main__":
    main()