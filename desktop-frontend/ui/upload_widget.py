from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFileDialog, QMessageBox, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
import os

class UploadWidget(QWidget):
    def __init__(self, api_client, refresh_callback):
        super().__init__()
        self.api_client = api_client
        self.refresh_callback = refresh_callback
        self.selected_file = None
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        
        title = QLabel('Upload Dataset')
        title.setFont(QFont('Segoe UI', 24, QFont.Bold))
        layout.addWidget(title)
        
        subtitle = QLabel('Upload your chemical equipment CSV data for analysis')
        subtitle.setFont(QFont('Segoe UI', 11))
        subtitle.setStyleSheet('color: #6b7280; margin-bottom: 20px;')
        layout.addWidget(subtitle)
        
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                border: 1px solid #e5e7eb;
                padding: 40px;
            }
        """)
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(30)
        
        self.file_label = QLabel('No file selected')
        self.file_label.setFont(QFont('Segoe UI', 12))
        self.file_label.setStyleSheet('color: #6b7280; padding: 20px; background-color: #f9fafb; border-radius: 8px;')
        self.file_label.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(self.file_label)
        
        select_btn = QPushButton('Select CSV File')
        select_btn.setFixedHeight(50)
        select_btn.setStyleSheet("""
            QPushButton {
                background-color: #f3f4f6;
                color: #374151;
                border: 2px dashed #d1d5db;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #e5e7eb;
                border-color: #3b82f6;
            }
        """)
        select_btn.clicked.connect(self.select_file)
        card_layout.addWidget(select_btn)
        
        upload_btn = QPushButton('Upload Dataset')
        upload_btn.setFixedHeight(50)
        upload_btn.clicked.connect(self.upload_file)
        card_layout.addWidget(upload_btn)
        
        info = QLabel('Expected CSV Format:\nEquipment Name, Type, Flowrate, Pressure, Temperature')
        info.setFont(QFont('Segoe UI', 10))
        info.setStyleSheet('color: #6b7280; padding: 20px; background-color: #f9fafb; border-radius: 8px;')
        info.setWordWrap(True)
        card_layout.addWidget(info)
        
        layout.addWidget(card)
        layout.addStretch()
        
    def select_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, 'Select CSV File', '', 'CSV Files (*.csv)'
        )
        if file_path:
            self.selected_file = file_path
            self.file_label.setText(f'Selected: {os.path.basename(file_path)}')
            self.file_label.setStyleSheet('color: #3b82f6; padding: 20px; background-color: #eff6ff; border-radius: 8px;')
            
    def upload_file(self):
        if not self.selected_file:
            QMessageBox.warning(self, 'No File', 'Please select a CSV file first')
            return
        
        try:
            filename = os.path.basename(self.selected_file)
            self.api_client.upload_csv(self.selected_file, filename)
            QMessageBox.information(self, 'Success', 'File uploaded successfully!')
            self.selected_file = None
            self.file_label.setText('No file selected')
            self.file_label.setStyleSheet('color: #6b7280; padding: 20px; background-color: #f9fafb; border-radius: 8px;')
            self.refresh_callback()
        except Exception as e:
            QMessageBox.critical(self, 'Upload Failed', str(e))