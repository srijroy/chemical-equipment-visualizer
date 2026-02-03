from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QStackedWidget, QPushButton, QLabel, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QIcon
from ui.dashboard_widget import DashboardWidget
from ui.upload_widget import UploadWidget
from ui.history_widget import HistoryWidget

class MainWindow(QMainWindow):
    def __init__(self, api_client):
        super().__init__()
        self.api_client = api_client
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle('ChemViz Pro - Desktop')
        self.setGeometry(100, 100, 1400, 900)
        
        main_widget = QWidget()
        main_layout = QHBoxLayout(main_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        sidebar = self.create_sidebar()
        main_layout.addWidget(sidebar)
        
        self.content_stack = QStackedWidget()
        self.dashboard_widget = DashboardWidget(self.api_client)
        self.upload_widget = UploadWidget(self.api_client, self.refresh_data)
        self.history_widget = HistoryWidget(self.api_client)
        
        self.content_stack.addWidget(self.dashboard_widget)
        self.content_stack.addWidget(self.upload_widget)
        self.content_stack.addWidget(self.history_widget)
        
        main_layout.addWidget(self.content_stack, 1)
        
        self.setCentralWidget(main_widget)
        self.show_dashboard()
        
    def create_sidebar(self):
        sidebar = QFrame()
        sidebar.setFixedWidth(250)
        sidebar.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #3b82f6, stop:1 #2563eb);
                border-right: 1px solid #1e40af;
            }
        """)
        
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        header = QLabel('ChemViz Pro')
        header.setFont(QFont('Segoe UI', 18, QFont.Bold))
        header.setStyleSheet('color: white; padding: 30px 20px;')
        header.setAlignment(Qt.AlignCenter)
        layout.addWidget(header)
        
        self.btn_dashboard = self.create_nav_button('Dashboard', True)
        self.btn_upload = self.create_nav_button('Upload Dataset', False)
        self.btn_history = self.create_nav_button('Upload History', False)
        
        self.btn_dashboard.clicked.connect(self.show_dashboard)
        self.btn_upload.clicked.connect(self.show_upload)
        self.btn_history.clicked.connect(self.show_history)
        
        layout.addWidget(self.btn_dashboard)
        layout.addWidget(self.btn_upload)
        layout.addWidget(self.btn_history)
        layout.addStretch()
        
        return sidebar
        
    def create_nav_button(self, text, active=False):
        btn = QPushButton(text)
        btn.setFixedHeight(60)
        if active:
            btn.setStyleSheet("""
                QPushButton {
                    background-color: rgba(255, 255, 255, 0.2);
                    color: white;
                    border: none;
                    text-align: left;
                    padding-left: 30px;
                    font-size: 14px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: rgba(255, 255, 255, 0.3);
                }
            """)
        else:
            btn.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                    color: rgba(255, 255, 255, 0.8);
                    border: none;
                    text-align: left;
                    padding-left: 30px;
                    font-size: 14px;
                }
                QPushButton:hover {
                    background-color: rgba(255, 255, 255, 0.1);
                    color: white;
                }
            """)
        return btn
        
    def set_active_button(self, button):
        for btn in [self.btn_dashboard, self.btn_upload, self.btn_history]:
            btn.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                    color: rgba(255, 255, 255, 0.8);
                    border: none;
                    text-align: left;
                    padding-left: 30px;
                    font-size: 14px;
                }
                QPushButton:hover {
                    background-color: rgba(255, 255, 255, 0.1);
                    color: white;
                }
            """)
        
        button.setStyleSheet("""
            QPushButton {
                background-color: rgba(255, 255, 255, 0.2);
                color: white;
                border: none;
                text-align: left;
                padding-left: 30px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.3);
            }
        """)
        
    def show_dashboard(self):
        self.content_stack.setCurrentWidget(self.dashboard_widget)
        self.set_active_button(self.btn_dashboard)
        self.dashboard_widget.load_data()
        
    def show_upload(self):
        self.content_stack.setCurrentWidget(self.upload_widget)
        self.set_active_button(self.btn_upload)
        
    def show_history(self):
        self.content_stack.setCurrentWidget(self.history_widget)
        self.set_active_button(self.btn_history)
        self.history_widget.load_data()
        
    def refresh_data(self):
        self.dashboard_widget.load_data()
        self.history_widget.load_data()