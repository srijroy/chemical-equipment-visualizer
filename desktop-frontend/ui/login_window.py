from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QMessageBox, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from api_client import APIClient
from ui.main_window import MainWindow

class LoginWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.api_client = APIClient()
        self.main_window = None
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle('ChemViz Pro - Login')
        self.setFixedSize(450, 550)
        self.setStyleSheet("""
            QDialog {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #667eea, stop:1 #764ba2);
            }
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(40, 40, 40, 40)
        
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 16px;
                padding: 40px;
            }
        """)
        
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(20)
        
        title = QLabel('ChemViz Pro')
        title.setFont(QFont('Segoe UI', 28, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet('color: #3b82f6;')
        card_layout.addWidget(title)
        
        subtitle = QLabel('Chemical Equipment Data Visualizer')
        subtitle.setFont(QFont('Segoe UI', 11))
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet('color: #6b7280; margin-bottom: 20px;')
        card_layout.addWidget(subtitle)
        
        username_label = QLabel('Username')
        username_label.setFont(QFont('Segoe UI', 10, QFont.Bold))
        username_label.setStyleSheet('color: #374151;')
        card_layout.addWidget(username_label)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText('Enter your username')
        self.username_input.setFixedHeight(45)
        card_layout.addWidget(self.username_input)
        
        password_label = QLabel('Password')
        password_label.setFont(QFont('Segoe UI', 10, QFont.Bold))
        password_label.setStyleSheet('color: #374151;')
        card_layout.addWidget(password_label)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText('Enter your password')
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setFixedHeight(45)
        card_layout.addWidget(self.password_input)
        
        self.login_button = QPushButton('Sign In')
        self.login_button.setFixedHeight(50)
        self.login_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #3b82f6, stop:1 #2563eb);
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #2563eb, stop:1 #1d4ed8);
            }
        """)
        self.login_button.clicked.connect(self.handle_login)
        card_layout.addWidget(self.login_button)
        
        demo_label = QLabel('Demo: admin / admin')
        demo_label.setFont(QFont('Segoe UI', 9))
        demo_label.setAlignment(Qt.AlignCenter)
        demo_label.setStyleSheet('color: #9ca3af; margin-top: 10px;')
        card_layout.addWidget(demo_label)
        
        layout.addWidget(card)
        self.setLayout(layout)
        
    def handle_login(self):
        username = self.username_input.text()
        password = self.password_input.text()
        
        if not username or not password:
            QMessageBox.warning(self, 'Error', 'Please fill in all fields')
            return
        
        try:
            result = self.api_client.login(username, password)
            self.api_client.set_token(result['access'])
            
            self.main_window = MainWindow(self.api_client)
            self.main_window.show()
            self.close()
            
        except Exception as e:
            QMessageBox.critical(self, 'Login Failed', str(e))