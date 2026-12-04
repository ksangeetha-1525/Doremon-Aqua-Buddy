from PyQt6.QtCore import QObject, QTimer
from ui.transparent_window import AquaBuddyWindow

class ReminderController(QObject):
    def __init__(self):
        super().__init__()
        
        # 1. Load our window
        self.window = AquaBuddyWindow()
        
        # 2. CONNECT BUTTONS: Tell Python what functions to run when buttons are clicked
        self.window.btn_snooze.clicked.connect(self.handle_snooze)
        self.window.btn_drank.clicked.connect(self.handle_drank)
        
        # 3. Create background timer clock
        self.timer = QTimer()
        self.timer.timeout.connect(self.window.walk_in)
        
        # Show the character for the very first time
        self.window.walk_in()
        
    def handle_snooze(self):
        # Character walks away
        self.window.walk_out()
        
        # 💡 SNOOZE: Set timer for 5 minutes (5 * 60 * 1000 milliseconds)
        self.timer.start(5 * 60 * 1000)
        print("Snoozed! Doraemon will remind you again in 5 minutes.")
        
    def handle_drank(self):
        # Character walks away
        self.window.walk_out()
        
        # 💡 DRANK: Set timer for 30 minutes (30 * 60 * 1000 milliseconds)
        self.timer.start(30 * 60 * 1000)
        print("Great job drinking water! Doraemon will return in 30 minutes.")