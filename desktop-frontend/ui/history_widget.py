from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QTableWidget, QTableWidgetItem, 
                             QMessageBox, QHeaderView, QDialog, QTextEdit)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from datetime import datetime

class HistoryWidget(QWidget):
    def __init__(self, api_client):
        super().__init__()
        self.api_client = api_client
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        
        header = QHBoxLayout()
        title = QLabel('Upload History')
        title.setFont(QFont('Segoe UI', 24, QFont.Bold))
        header.addWidget(title)
        
        refresh_btn = QPushButton('Refresh')
        refresh_btn.setFixedSize(100, 40)
        refresh_btn.clicked.connect(self.load_data)
        header.addWidget(refresh_btn)
        header.addStretch()
        
        layout.addLayout(header)
        
        subtitle = QLabel('View and manage your uploaded datasets')
        subtitle.setFont(QFont('Segoe UI', 11))
        subtitle.setStyleSheet('color: #6b7280;')
        layout.addWidget(subtitle)
        
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            'Filename', 'Records', 'Avg Flowrate', 
            'Avg Pressure', 'Uploaded', 'Actions'
        ])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: white;
                border: 1px solid #e5e7eb;
                border-radius: 8px;
            }
            QTableWidget::item {
                padding: 10px;
            }
            QHeaderView::section {
                background-color: #f3f4f6;
                padding: 12px;
                border: none;
                font-weight: bold;
                color: #374151;
            }
        """)
        layout.addWidget(self.table)
        
    def load_data(self):
        try:
            data = self.api_client.get_uploads()
            uploads = data.get('results', [])
            
            self.table.setRowCount(len(uploads))
            
            for row, upload in enumerate(uploads):
                self.table.setItem(row, 0, QTableWidgetItem(upload['filename']))
                self.table.setItem(row, 1, QTableWidgetItem(str(upload['total_records'])))
                self.table.setItem(row, 2, QTableWidgetItem(f"{upload.get('avg_flowrate', 0):.2f}"))
                self.table.setItem(row, 3, QTableWidgetItem(f"{upload.get('avg_pressure', 0):.2f}"))
                
                date_str = upload['uploaded_at'].split('T')[0]
                self.table.setItem(row, 4, QTableWidgetItem(date_str))
                
                action_widget = QWidget()
                action_layout = QHBoxLayout(action_widget)
                action_layout.setContentsMargins(5, 0, 5, 0)
                action_layout.setSpacing(5)
                
                preview_btn = QPushButton('Preview')
                preview_btn.setFixedSize(80, 30)
                preview_btn.clicked.connect(lambda checked, uid=upload['id']: self.preview_upload(uid))
                action_layout.addWidget(preview_btn)
                
                delete_btn = QPushButton('Delete')
                delete_btn.setFixedSize(80, 30)
                delete_btn.setStyleSheet("""
                    QPushButton {
                        background-color: #ef4444;
                        color: white;
                    }
                    QPushButton:hover {
                        background-color: #dc2626;
                    }
                """)
                delete_btn.clicked.connect(lambda checked, uid=upload['id']: self.delete_upload(uid))
                action_layout.addWidget(delete_btn)
                
                action_layout.addStretch()
                self.table.setCellWidget(row, 5, action_widget)
                
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Failed to load uploads: {str(e)}')
            
    def preview_upload(self, upload_id):
        try:
            preview_data = self.api_client.get_preview(upload_id)
            
            dialog = QDialog(self)
            dialog.setWindowTitle('Dataset Preview')
            dialog.setGeometry(200, 200, 900, 600)
            
            layout = QVBoxLayout(dialog)
            
            info_label = QLabel(f"Showing first 20 rows of {preview_data['total_rows']} total records")
            info_label.setFont(QFont('Segoe UI', 11))
            layout.addWidget(info_label)
            
            table = QTableWidget()
            columns = preview_data['columns']
            data = preview_data['data']
            
            table.setColumnCount(len(columns))
            table.setHorizontalHeaderLabels(columns)
            table.setRowCount(len(data))
            
            for row_idx, row_data in enumerate(data):
                for col_idx, col_name in enumerate(columns):
                    value = str(row_data.get(col_name, ''))
                    table.setItem(row_idx, col_idx, QTableWidgetItem(value))
            
            table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
            layout.addWidget(table)
            
            close_btn = QPushButton('Close')
            close_btn.clicked.connect(dialog.close)
            layout.addWidget(close_btn)
            
            dialog.exec_()
            
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Failed to load preview: {str(e)}')
            
    def delete_upload(self, upload_id):
        reply = QMessageBox.question(
            self, 'Confirm Delete', 
            'Are you sure you want to delete this dataset?',
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                self.api_client.delete_upload(upload_id)
                QMessageBox.information(self, 'Success', 'Dataset deleted successfully!')
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self, 'Error', f'Failed to delete: {str(e)}')