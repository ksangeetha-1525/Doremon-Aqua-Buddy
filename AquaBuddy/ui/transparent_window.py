import os
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QApplication
from PyQt6.QtCore import Qt, QPropertyAnimation, QPoint, QEasingCurve, QSize
from PyQt6.QtGui import QMovie, QFont

class AquaBuddyWindow(QWidget):
    def __init__(self):
        super().__init__()
        
        # 1. Window setup (Frameless, Transparent, Always on Top)
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint | 
            Qt.WindowType.WindowStaysOnTopHint | 
            Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.resize(300, 250)
        
        # 2. Track screen coordinates for the slide-in path
        screen = QApplication.primaryScreen().availableGeometry()
        self.screen_width = screen.width()
        self.screen_height = screen.height()
        
        self.end_x = self.screen_width - self.width() - 20
        self.y_pos = self.screen_height - self.height() - 40
        self.start_x = self.screen_width 
        
        self.move(self.start_x, self.y_pos)
        
        # 3. Main Vertical Layout 
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(5, 5, 5, 5)
        main_layout.setSpacing(0) 
        main_layout.setAlignment(Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignHCenter)

        # 4. Animated Character Label
        self.character_label = QLabel(self)
        self.character_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # 💡 ADD THIS LINE: Explicitly forces the label container to be transparent
        self.character_label.setStyleSheet("background-color: transparent; background: transparent;")
        
        main_layout.addWidget(self.character_label)
        
        # 5. Buttons Section
        button_layout = QHBoxLayout()
        button_layout.setSpacing(6) 
        button_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.btn_drank = QPushButton("✅ Yes, I Drank")
        self.btn_snooze = QPushButton("😴 Snooze")
        
        small_button_style = """
            QPushButton {
                background-color: #E1F0FA; 
                color: #1261A0; 
                font-family: 'Segoe UI', Arial;
                font-size: 11px; 
                font-weight: bold;
                border: 1px solid #4DA8DA;
                border-radius: 6px; 
                padding: 4px 8px;   
                max-width: 105px;   
            }
            QPushButton:hover { background-color: #4DA8DA; color: white; }
            QPushButton:pressed { background-color: #072F5F; color: white; }
        """
        self.btn_drank.setStyleSheet(small_button_style)
        self.btn_snooze.setStyleSheet(small_button_style)
        
        button_layout.addWidget(self.btn_drank)
        button_layout.addWidget(self.btn_snooze)
        main_layout.addLayout(button_layout)

        # Keeps track of the currently running animation
        self.current_movie = None

    def play_gif(self, gif_name):
        """ Core GIF Engine: Safely closes previous animations and starts the new one """
        gif_path = os.path.join("assets", gif_name)
        
        if os.path.exists(gif_path):
            # If an old GIF is active, shut it down cleanly first
            if self.current_movie:
                self.current_movie.stop()
                
            self.current_movie = QMovie(gif_path)
            self.current_movie.setScaledSize(QSize(180, 180)) # Scale to match window constraints
            self.character_label.setMovie(self.current_movie)
            self.current_movie.start()
        else:
            # Fallback if a file name is misspelled
            self.character_label.setMovie(None) 
            self.character_label.setText("🤖")
            self.character_label.setFont(QFont("Arial", 100))

    def walk_in(self):
        """ Stage 1: Load entry GIF and slide window from right to left """
        self.show()
        self.play_gif("walk_in.gif") 
        
        self.walk_animation = QPropertyAnimation(self, b"pos")
        self.walk_animation.setDuration(1800)
        self.walk_animation.setStartValue(QPoint(self.start_x, self.y_pos))
        self.walk_animation.setEndValue(QPoint(self.end_x, self.y_pos))
        self.walk_animation.setEasingCurve(QEasingCurve.Type.OutBack)
        
        # When slide finishes, run the handle_arrival state
        self.walk_animation.finished.connect(self.handle_arrival)
        self.walk_animation.start()

    def handle_arrival(self):
        """ Stage 2: Automatically swap to the main presentation view upon landing """
        self.play_gif("show_bottle.gif")

    def walk_out(self):
        """ Stage 3: Load exit GIF and slide window back off-screen to the right """
        self.play_gif("walk_out.gif")
        
        self.exit_animation = QPropertyAnimation(self, b"pos")
        self.exit_animation.setDuration(1500) 
        self.exit_animation.setStartValue(self.pos())
        self.exit_animation.setEndValue(QPoint(self.start_x, self.y_pos))
        self.exit_animation.setEasingCurve(QEasingCurve.Type.InQuad) 
        
        # When fully off-screen, completely hide the window frame
        self.exit_animation.finished.connect(self.hide)
        self.exit_animation.start()