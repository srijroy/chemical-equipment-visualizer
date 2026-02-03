import sys
import requests
import pandas as pd
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFileDialog, QMessageBox, QTableWidget,
    QTableWidgetItem, QTabWidget, QLineEdit, QDialog, QFormLayout,
    QListWidget, QGroupBox, QGridLayout, QScrollArea, QFrame,
    QShortcut, QStatusBar, QProgressBar
)
from PyQt5.QtCore import Qt, QTimer, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QColor, QPalette, QKeySequence
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import matplotlib

# Ensure matplotlib backend is set properly
matplotlib.use('Qt5Agg')

# API Configuration
BASE_URL = "http://127.0.0.1:8000/api"
TOKEN_URL = f"{BASE_URL}/token/"
UPLOADS_URL = f"{BASE_URL}/uploads/"
DASHBOARD_URL = f"{BASE_URL}/dashboard/"


class UploadThread(QThread):
    """Thread for handling file upload"""
    upload_complete = pyqtSignal(dict)
    upload_error = pyqtSignal(str)
    progress = pyqtSignal(int)
    
    def __init__(self, file_path, headers):
        super().__init__()
        self.file_path = file_path
        self.headers = headers
    
    def run(self):
        try:
            with open(self.file_path, 'rb') as f:
                files = {'file': f}
                response = requests.post(UPLOADS_URL, files=files, headers=self.headers, timeout=30)
            
            if response.status_code == 201:
                data = response.json()
                self.upload_complete.emit(data)
            else:
                error_msg = response.json().get('error', f'Status: {response.status_code}') if response.content else f'Status: {response.status_code}'
                self.upload_error.emit(error_msg)
        except Exception as e:
            self.upload_error.emit(str(e))


class DashboardThread(QThread):
    """Thread for fetching dashboard data"""
    dashboard_ready = pyqtSignal(dict)
    dashboard_error = pyqtSignal(str)
    
    def __init__(self, headers):
        super().__init__()
        self.headers = headers
    
    def run(self):
        try:
            response = requests.get(DASHBOARD_URL, headers=self.headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                self.dashboard_ready.emit(data)
            else:
                error_msg = f'Status: {response.status_code}'
                self.dashboard_error.emit(error_msg)
        except Exception as e:
            self.dashboard_error.emit(str(e))


class LoginDialog(QDialog):
    """Login dialog for JWT authentication"""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login - Chemical Equipment Visualizer")
        self.setFixedSize(400, 200)
        self.token = None
        
        layout = QFormLayout()
        
        # Title
        title = QLabel("Chemical Equipment Visualizer")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addRow(title)
        
        # Username
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter username")
        layout.addRow("Username:", self.username_input)
        
        # Password
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.setEchoMode(QLineEdit.Password)
        layout.addRow("Password:", self.password_input)
        
        # Login button
        self.login_btn = QPushButton("Login")
        self.login_btn.clicked.connect(self.login)
        self.login_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                padding: 10px;
                font-size: 14px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        layout.addRow(self.login_btn)
        
        # Skip login button (for testing without auth)
        skip_btn = QPushButton("Skip Login (Testing)")
        skip_btn.clicked.connect(self.skip_login)
        skip_btn.setStyleSheet("""
            QPushButton {
                background-color: #999;
                color: white;
                padding: 8px;
                font-size: 12px;
                border-radius: 5px;
            }
        """)
        layout.addRow(skip_btn)
        
        self.setLayout(layout)
        
    def login(self):
        """Authenticate user and get JWT token"""
        username = self.username_input.text()
        password = self.password_input.text()
        
        if not username or not password:
            QMessageBox.warning(self, "Error", "Please enter username and password")
            return
        
        try:
            response = requests.post(TOKEN_URL, json={
                "username": username,
                "password": password
            })
            
            if response.status_code == 200:
                data = response.json()
                self.token = data.get("access")
                self.accept()
            else:
                QMessageBox.warning(self, "Login Failed", "Invalid credentials")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Connection error: {str(e)}")
    
    def skip_login(self):
        """Skip login for testing purposes"""
        self.token = None
        self.accept()


class StatCard(QFrame):
    """Custom widget for displaying statistics"""
    def __init__(self, title, value, color="#4CAF50"):
        super().__init__()
        self.setFrameStyle(QFrame.Box | QFrame.Raised)
        self.setLineWidth(2)
        
        layout = QVBoxLayout()
        
        # Title
        title_label = QLabel(title)
        title_label.setFont(QFont("Arial", 10))
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("color: #666;")
        
        # Value
        value_label = QLabel(str(value))
        value_label.setFont(QFont("Arial", 24, QFont.Bold))
        value_label.setAlignment(Qt.AlignCenter)
        value_label.setStyleSheet(f"color: {color};")
        
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        
        self.setLayout(layout)
        self.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
                padding: 15px;
            }
        """)


class MainWindow(QMainWindow):
    def __init__(self, token=None):
        super().__init__()
        self.token = token
        self.headers = {"Authorization": f"Bearer {token}"} if token else {}
        self.current_upload_id = None
        
        self.setWindowTitle("Chemical Equipment Parameter Visualizer - Desktop")
        self.setGeometry(100, 100, 1200, 800)
        
        # Set application style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QPushButton {
                background-color: #2196F3;
                color: white;
                padding: 10px 20px;
                font-size: 14px;
                border-radius: 5px;
                border: none;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QTabWidget::pane {
                border: 1px solid #ddd;
                background-color: white;
            }
            QTabBar::tab {
                background-color: #e0e0e0;
                padding: 10px 20px;
                margin-right: 2px;
            }
            QTabBar::tab:selected {
                background-color: #2196F3;
                color: white;
            }
        """)
        
        # Create main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        layout = QVBoxLayout()
        
        # Header
        header = self.create_header()
        layout.addWidget(header)
        
        # Tab widget
        self.tabs = QTabWidget()
        self.tabs.addTab(self.create_dashboard_tab(), "📊 Dashboard")
        self.tabs.addTab(self.create_upload_tab(), "📤 Upload Dataset")
        self.tabs.addTab(self.create_history_tab(), "📜 History")
        self.tabs.addTab(self.create_analytics_tab(), "📈 Analytics")
        
        layout.addWidget(self.tabs)
        
        main_widget.setLayout(layout)
        
        # Add status bar
        self.statusBar = QStatusBar()
        self.setStatusBar(self.statusBar)
        self.statusBar.showMessage("Ready")
        
        # Load initial data
        QTimer.singleShot(100, self.load_dashboard_data)
        
        # Add refresh shortcut (Ctrl+R)
        refresh_shortcut = QShortcut(QKeySequence("Ctrl+R"), self)
        refresh_shortcut.activated.connect(self.load_dashboard_data)
        
        # Track upload thread
        self.upload_thread = None
        self.dashboard_thread = None
        
    def create_header(self):
        """Create application header"""
        header = QWidget()
        header.setStyleSheet("""
            QWidget {
                background-color: #1976D2;
                color: white;
                padding: 20px;
            }
        """)
        
        layout = QHBoxLayout()
        
        # Title
        title = QLabel("🧪 Chemical Equipment Parameter Visualizer")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setStyleSheet("color: white;")
        
        # Refresh button
        refresh_btn = QPushButton("🔄 Refresh Dashboard")
        refresh_btn.clicked.connect(self.load_dashboard_data)
        refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: #1976D2;
                padding: 8px 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #f0f0f0;
            }
        """)
        
        layout.addWidget(title)
        layout.addStretch()
        layout.addWidget(refresh_btn)
        
        header.setLayout(layout)
        return header
    
    def create_dashboard_tab(self):
        """Create dashboard with statistics and charts"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Statistics cards
        self.stats_layout = QHBoxLayout()
        layout.addLayout(self.stats_layout)
        
        # Charts section
        charts_widget = QWidget()
        charts_layout = QHBoxLayout()
        
        # Temperature trend chart
        self.temp_figure = Figure(figsize=(5, 4))
        self.temp_canvas = FigureCanvas(self.temp_figure)
        charts_layout.addWidget(self.temp_canvas)
        
        # Equipment distribution chart
        self.dist_figure = Figure(figsize=(5, 4))
        self.dist_canvas = FigureCanvas(self.dist_figure)
        charts_layout.addWidget(self.dist_canvas)
        
        charts_widget.setLayout(charts_layout)
        layout.addWidget(charts_widget)
        
        widget.setLayout(layout)
        return widget
    
    def create_upload_tab(self):
        """Create upload interface"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Upload section
        upload_group = QGroupBox("Upload New Dataset")
        upload_group.setStyleSheet("""
            QGroupBox {
                font-size: 16px;
                font-weight: bold;
                padding: 20px;
                margin-top: 10px;
            }
        """)
        upload_layout = QVBoxLayout()
        
        # Instructions
        instructions = QLabel("Select a CSV file containing equipment parameters")
        instructions.setWordWrap(True)
        upload_layout.addWidget(instructions)
        
        # File info
        self.file_label = QLabel("No file selected")
        self.file_label.setStyleSheet("color: #666; font-style: italic;")
        upload_layout.addWidget(self.file_label)
        
        # Progress bar
        self.upload_progress = QProgressBar()
        self.upload_progress.setVisible(False)
        upload_layout.addWidget(self.upload_progress)
        
        # Buttons
        btn_layout = QHBoxLayout()
        
        self.select_btn = QPushButton("📁 Select CSV File")
        self.select_btn.clicked.connect(self.select_file)
        btn_layout.addWidget(self.select_btn)
        
        self.upload_btn = QPushButton("📤 Upload to Server")
        self.upload_btn.clicked.connect(self.upload_file)
        self.upload_btn.setEnabled(False)
        btn_layout.addWidget(self.upload_btn)
        
        upload_layout.addLayout(btn_layout)
        upload_group.setLayout(upload_layout)
        layout.addWidget(upload_group)
        
        # Preview section
        preview_group = QGroupBox("Dataset Preview")
        preview_group.setStyleSheet("""
            QGroupBox {
                font-size: 16px;
                font-weight: bold;
                padding: 20px;
                margin-top: 10px;
            }
        """)
        preview_layout = QVBoxLayout()
        
        self.preview_table = QTableWidget()
        self.preview_table.setAlternatingRowColors(True)
        preview_layout.addWidget(self.preview_table)
        
        preview_group.setLayout(preview_layout)
        layout.addWidget(preview_group)
        
        layout.addStretch()
        widget.setLayout(layout)
        return widget
    
    def create_history_tab(self):
        """Create upload history view"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # History list
        self.history_list = QListWidget()
        self.history_list.itemClicked.connect(self.load_dataset_details)
        layout.addWidget(QLabel("Recent Uploads:"))
        layout.addWidget(self.history_list)
        
        # Details section
        details_group = QGroupBox("Dataset Details")
        details_layout = QVBoxLayout()
        
        self.details_label = QLabel("Select a dataset to view details")
        self.details_label.setWordWrap(True)
        details_layout.addWidget(self.details_label)
        
        details_group.setLayout(details_layout)
        layout.addWidget(details_group)
        
        widget.setLayout(layout)
        return widget
    
    def create_analytics_tab(self):
        """Create detailed analytics view"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Summary section
        self.summary_label = QLabel("Upload a dataset to view analytics")
        self.summary_label.setWordWrap(True)
        self.summary_label.setStyleSheet("font-size: 14px; padding: 10px;")
        layout.addWidget(self.summary_label)
        
        # Multiple charts
        charts_widget = QWidget()
        charts_layout = QGridLayout()
        
        # Flowrate chart
        self.flow_figure = Figure(figsize=(4, 3))
        self.flow_canvas = FigureCanvas(self.flow_figure)
        charts_layout.addWidget(QLabel("Flowrate Analysis"), 0, 0)
        charts_layout.addWidget(self.flow_canvas, 1, 0)
        
        # Pressure chart
        self.pressure_figure = Figure(figsize=(4, 3))
        self.pressure_canvas = FigureCanvas(self.pressure_figure)
        charts_layout.addWidget(QLabel("Pressure Analysis"), 0, 1)
        charts_layout.addWidget(self.pressure_canvas, 1, 1)
        
        # Temperature distribution
        self.temp_dist_figure = Figure(figsize=(4, 3))
        self.temp_dist_canvas = FigureCanvas(self.temp_dist_figure)
        charts_layout.addWidget(QLabel("Temperature Distribution"), 2, 0)
        charts_layout.addWidget(self.temp_dist_canvas, 3, 0)
        
        # Equipment type pie chart
        self.type_figure = Figure(figsize=(4, 3))
        self.type_canvas = FigureCanvas(self.type_figure)
        charts_layout.addWidget(QLabel("Equipment Type Distribution"), 2, 1)
        charts_layout.addWidget(self.type_canvas, 3, 1)
        
        charts_widget.setLayout(charts_layout)
        layout.addWidget(charts_widget)
        
        widget.setLayout(layout)
        return widget
    
    def select_file(self):
        """Select CSV file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select CSV File", "", "CSV Files (*.csv);;All Files (*)"
        )
        
        if file_path:
            self.selected_file = file_path
            self.file_label.setText(f"Selected: {file_path}")
            self.upload_btn.setEnabled(True)
            self.preview_csv(file_path)
    
    def preview_csv(self, file_path):
        """Preview CSV data in table"""
        try:
            df = pd.read_csv(file_path)
            
            # Set table dimensions
            self.preview_table.setRowCount(min(len(df), 10))
            self.preview_table.setColumnCount(len(df.columns))
            self.preview_table.setHorizontalHeaderLabels(df.columns.tolist())
            
            # Fill table
            for i in range(min(len(df), 10)):
                for j, col in enumerate(df.columns):
                    item = QTableWidgetItem(str(df.iloc[i, j]))
                    self.preview_table.setItem(i, j, item)
            
            self.preview_table.resizeColumnsToContents()
            
        except Exception as e:
            QMessageBox.warning(self, "Preview Error", f"Could not preview file: {str(e)}")
    
    def upload_file(self):
        """Upload CSV to server"""
        if not hasattr(self, 'selected_file'):
            QMessageBox.warning(self, "No File", "Please select a file first")
            return
        
        # Disable upload button and show progress
        self.upload_btn.setEnabled(False)
        self.select_btn.setEnabled(False)
        self.upload_progress.setVisible(True)
        self.upload_progress.setRange(0, 0)  # Indeterminate progress
        
        # Start upload in thread
        self.upload_thread = UploadThread(self.selected_file, self.headers)
        self.upload_thread.upload_complete.connect(self.on_upload_complete)
        self.upload_thread.upload_error.connect(self.on_upload_error)
        self.upload_thread.start()
    
    def on_upload_complete(self, data):
        """Handle successful upload"""
        self.upload_progress.setVisible(False)
        self.current_upload_id = data.get('id')
        
        # Show success message
        QMessageBox.information(self, "Success", "File uploaded successfully!")
        
        # Clear UI
        self.file_label.setText("No file selected")
        self.upload_btn.setEnabled(False)
        self.select_btn.setEnabled(True)
        self.preview_table.clear()
        self.preview_table.setRowCount(0)
        self.preview_table.setColumnCount(0)
        
        # Force immediate dashboard refresh with delay
        self.statusBar.showMessage("Refreshing dashboard...", 3000)
        QTimer.singleShot(100, self.load_dashboard_data)
        
        # Switch to dashboard tab to see the update
        self.tabs.setCurrentIndex(0)
        
        # Also load history and analytics
        QTimer.singleShot(500, self.load_history)
        if self.current_upload_id:
            QTimer.singleShot(800, lambda: self.load_dataset_analytics(self.current_upload_id))
    
    def on_upload_error(self, error_msg):
        """Handle upload error"""
        self.upload_progress.setVisible(False)
        self.upload_btn.setEnabled(True)
        self.select_btn.setEnabled(True)
        QMessageBox.critical(self, "Upload Error", f"Upload failed: {error_msg}")
    
    def load_dashboard_data(self):
        """Load dashboard data in separate thread"""
        print("Loading dashboard data...")
        self.statusBar.showMessage("Loading dashboard...")
        
        # Clear previous stats
        while self.stats_layout.count():
            child = self.stats_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
        
        # Add loading indicator
        loading_card = StatCard("Loading", "Please wait...", "#FF9800")
        self.stats_layout.addWidget(loading_card)
        
        # Clear charts
        self.temp_figure.clear()
        ax_temp = self.temp_figure.add_subplot(111)
        ax_temp.text(0.5, 0.5, 'Loading...', ha='center', va='center', fontsize=12)
        self.temp_canvas.draw()
        
        self.dist_figure.clear()
        ax_dist = self.dist_figure.add_subplot(111)
        ax_dist.text(0.5, 0.5, 'Loading...', ha='center', va='center', fontsize=12)
        self.dist_canvas.draw()
        
        # Start dashboard thread
        self.dashboard_thread = DashboardThread(self.headers)
        self.dashboard_thread.dashboard_ready.connect(self.update_dashboard)
        self.dashboard_thread.dashboard_error.connect(self.on_dashboard_error)
        self.dashboard_thread.start()
    
    def update_dashboard(self, data):
        """Update dashboard with new data"""
        print("Dashboard data received:", data.keys())
        
        # Clear existing stats
        while self.stats_layout.count():
            child = self.stats_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
        
        # Add stat cards
        total_uploads = data.get('total_uploads', data.get('total_datasets', 0))
        data_points = data.get('total_data_points', data.get('total_records', 0))
        avg_temp = data.get('avg_temperature', data.get('avg_temperature_value', 0))
        equip_types = data.get('equipment_types', data.get('unique_equipment_count', 0))
        
        self.stats_layout.addWidget(StatCard("Total Uploads", total_uploads, "#2196F3"))
        self.stats_layout.addWidget(StatCard("Data Points", data_points, "#4CAF50"))
        self.stats_layout.addWidget(StatCard("Avg Temperature", f"{avg_temp:.1f}°", "#FF9800"))
        self.stats_layout.addWidget(StatCard("Equipment Types", equip_types, "#9C27B0"))
        
        # Plot temperature trends
        recent_data = data.get('recent_uploads', [])
        if not recent_data:
            recent_data = data.get('last_5_uploads', [])
        self.plot_temperature_trends(recent_data)
        
        # Plot equipment distribution
        dist_data = data.get('equipment_distribution', {})
        if not dist_data:
            dist_data = data.get('equipment_types_distribution', {})
        self.plot_equipment_distribution(dist_data)
        
        # Update status
        self.statusBar.showMessage(f"Dashboard updated with {total_uploads} datasets", 3000)
        
        # Force UI update
        QApplication.processEvents()
    
    def on_dashboard_error(self, error_msg):
        """Handle dashboard error"""
        print(f"Dashboard error: {error_msg}")
        
        # Clear stats
        while self.stats_layout.count():
            child = self.stats_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
        
        # Show error card
        error_card = StatCard("Error", error_msg, "#F44336")
        self.stats_layout.addWidget(error_card)
        
        # Clear charts
        self.temp_figure.clear()
        ax_temp = self.temp_figure.add_subplot(111)
        ax_temp.text(0.5, 0.5, f'Error: {error_msg}', ha='center', va='center', fontsize=10, color='red')
        self.temp_canvas.draw()
        
        self.dist_figure.clear()
        ax_dist = self.dist_figure.add_subplot(111)
        ax_dist.text(0.5, 0.5, f'Error: {error_msg}', ha='center', va='center', fontsize=10, color='red')
        self.dist_canvas.draw()
        
        self.statusBar.showMessage(f"Dashboard error: {error_msg}", 3000)
    
    def plot_temperature_trends(self, uploads):
        """Plot temperature trends from recent uploads"""
        self.temp_figure.clear()
        ax = self.temp_figure.add_subplot(111)
        
        if uploads and len(uploads) > 0:
            temperatures = []
            names = []
            for i, u in enumerate(uploads):
                temp = u.get('avg_temperature', 0)
                if temp:  # Only add if temperature exists
                    temperatures.append(temp)
                    name = u.get('name', f"Upload {i+1}")
                    names.append(name[:15])
            
            if temperatures:  # Only plot if we have data
                ax.plot(names, temperatures, marker='o', linewidth=2, markersize=8, color='#FF5722')
                ax.set_title('Temperature Trends - Recent Uploads', fontsize=12, fontweight='bold')
                ax.set_xlabel('Upload', fontsize=10)
                ax.set_ylabel('Avg Temperature (°C)', fontsize=10)
                ax.grid(True, alpha=0.3)
                ax.tick_params(axis='x', rotation=45)
            else:
                ax.text(0.5, 0.5, 'No temperature data', ha='center', va='center', fontsize=12)
        else:
            ax.text(0.5, 0.5, 'No recent uploads', ha='center', va='center', fontsize=12)
        
        self.temp_figure.tight_layout()
        self.temp_canvas.draw()
    
    def plot_equipment_distribution(self, distribution):
        """Plot equipment type distribution"""
        self.dist_figure.clear()
        ax = self.dist_figure.add_subplot(111)
        
        if distribution and len(distribution) > 0:
            types = list(distribution.keys())
            counts = list(distribution.values())
            
            colors = ['#2196F3', '#4CAF50', '#FF9800', '#9C27B0', '#F44336']
            ax.pie(counts, labels=types, autopct='%1.1f%%', startangle=90, colors=colors[:len(types)])
            ax.set_title('Equipment Type Distribution', fontsize=12, fontweight='bold')
        else:
            ax.text(0.5, 0.5, 'No distribution data', ha='center', va='center', fontsize=12)
        
        self.dist_canvas.draw()
    
    def load_history(self):
        """Load upload history"""
        try:
            response = requests.get(UPLOADS_URL, headers=self.headers, timeout=10)
            
            if response.status_code == 200:
                uploads = response.json()
                self.history_list.clear()
                
                for upload in uploads:
                    item_text = f"{upload.get('name', 'Unnamed')} - {upload.get('uploaded_at', '')[:10]}"
                    self.history_list.addItem(item_text)
                    # Store upload ID in item data
                    self.history_list.item(self.history_list.count() - 1).setData(Qt.UserRole, upload.get('id'))
        
        except Exception as e:
            print(f"History load error: {str(e)}")
    
    def load_dataset_details(self, item):
        """Load details for selected dataset"""
        upload_id = item.data(Qt.UserRole)
        
        try:
            response = requests.get(f"{UPLOADS_URL}{upload_id}/summary/", headers=self.headers)
            
            if response.status_code == 200:
                data = response.json()
                
                details_text = f"""
                <h3>Dataset Summary</h3>
                <p><b>Total Equipment:</b> {data.get('total_equipment', 'N/A')}</p>
                <p><b>Average Flowrate:</b> {data.get('avg_flowrate', 'N/A')}</p>
                <p><b>Average Pressure:</b> {data.get('avg_pressure', 'N/A')}</p>
                <p><b>Average Temperature:</b> {data.get('avg_temperature', 'N/A')}</p>
                <p><b>Equipment Types:</b> {', '.join(data.get('equipment_types', {}).keys())}</p>
                """
                
                self.details_label.setText(details_text)
                self.current_upload_id = upload_id
                
                # Load analytics
                self.load_dataset_analytics(upload_id)
        
        except Exception as e:
            self.details_label.setText(f"Error loading details: {str(e)}")
    
    def load_dataset_analytics(self, upload_id):
        """Load detailed analytics for dataset"""
        try:
            # Get dataset preview
            response = requests.get(f"{UPLOADS_URL}{upload_id}/preview/", headers=self.headers)
            
            if response.status_code == 200:
                data = response.json()
                
                # Handle both list and dict formats
                if isinstance(data, list):
                    df = pd.DataFrame(data)
                elif isinstance(data, dict):
                    # If data is dict with 'preview' key
                    if 'preview' in data:
                        df = pd.DataFrame(data['preview'])
                    # If data is dict with 'data' key
                    elif 'data' in data:
                        df = pd.DataFrame(data['data'])
                    else:
                        # Try to convert dict to DataFrame directly
                        df = pd.DataFrame([data])
                else:
                    self.summary_label.setText(f"Unexpected data format: {type(data)}")
                    return
                
                # Update summary
                summary_text = f"""
                <h2>Dataset Analytics</h2>
                <p><b>Total Records:</b> {len(df)}</p>
                <p><b>Columns:</b> {', '.join(df.columns.tolist())}</p>
                """
                self.summary_label.setText(summary_text)
                
                # Plot flowrate with error handling
                self.plot_flowrate_analysis(df)
                
                # Plot pressure with error handling
                self.plot_pressure_analysis(df)
                
                # Plot temperature distribution with error handling
                self.plot_temperature_distribution(df)
                
                # Plot equipment types with error handling
                self.plot_equipment_types(df)
        
        except Exception as e:
            error_msg = f"Error loading analytics: {str(e)}"
            print(error_msg)
            self.summary_label.setText(error_msg)
            self.show_empty_analytics()
    
    def show_empty_analytics(self):
        """Show empty analytics charts"""
        # Clear all charts
        for fig, canvas in [(self.flow_figure, self.flow_canvas), 
                          (self.pressure_figure, self.pressure_canvas),
                          (self.temp_dist_figure, self.temp_dist_canvas),
                          (self.type_figure, self.type_canvas)]:
            fig.clear()
            ax = fig.add_subplot(111)
            ax.text(0.5, 0.5, 'No data available', ha='center', va='center')
            canvas.draw()
    
    def plot_flowrate_analysis(self, df):
        """Plot flowrate analysis"""
        self.flow_figure.clear()
        ax = self.flow_figure.add_subplot(111)
        
        try:
            if 'Flowrate' in df.columns and len(df) > 0:
                flowrate_data = pd.to_numeric(df['Flowrate'], errors='coerce').dropna()
                if len(flowrate_data) > 0:
                    x_values = list(range(len(flowrate_data)))
                    ax.bar(x_values, flowrate_data, color='#2196F3', alpha=0.7)
                    ax.set_title('Flowrate by Equipment', fontsize=10, fontweight='bold')
                    ax.set_xlabel('Equipment Index', fontsize=9)
                    ax.set_ylabel('Flowrate', fontsize=9)
                    ax.grid(True, alpha=0.3, axis='y')
                else:
                    ax.text(0.5, 0.5, 'No valid Flowrate data', ha='center', va='center')
            else:
                ax.text(0.5, 0.5, 'No Flowrate column found', ha='center', va='center')
        except Exception as e:
            ax.text(0.5, 0.5, f'Error: {str(e)[:30]}', ha='center', va='center')
        
        self.flow_figure.tight_layout()
        self.flow_canvas.draw()
    
    def plot_pressure_analysis(self, df):
        """Plot pressure analysis"""
        self.pressure_figure.clear()
        ax = self.pressure_figure.add_subplot(111)
        
        try:
            if 'Pressure' in df.columns and len(df) > 0:
                pressure_data = pd.to_numeric(df['Pressure'], errors='coerce').dropna()
                if len(pressure_data) > 0:
                    ax.plot(pressure_data.values, marker='s', color='#4CAF50', linewidth=2, markersize=6)
                    ax.set_title('Pressure Trend', fontsize=10, fontweight='bold')
                    ax.set_xlabel('Equipment Index', fontsize=9)
                    ax.set_ylabel('Pressure', fontsize=9)
                    ax.grid(True, alpha=0.3)
                else:
                    ax.text(0.5, 0.5, 'No valid Pressure data', ha='center', va='center')
            else:
                ax.text(0.5, 0.5, 'No Pressure column found', ha='center', va='center')
        except Exception as e:
            ax.text(0.5, 0.5, f'Error: {str(e)[:30]}', ha='center', va='center')
        
        self.pressure_figure.tight_layout()
        self.pressure_canvas.draw()
    
    def plot_temperature_distribution(self, df):
        """Plot temperature distribution histogram"""
        self.temp_dist_figure.clear()
        ax = self.temp_dist_figure.add_subplot(111)
        
        try:
            if 'Temperature' in df.columns and len(df) > 0:
                temp_data = pd.to_numeric(df['Temperature'], errors='coerce').dropna()
                if len(temp_data) > 0:
                    ax.hist(temp_data, bins=10, color='#FF9800', alpha=0.7, edgecolor='black')
                    ax.set_title('Temperature Distribution', fontsize=10, fontweight='bold')
                    ax.set_xlabel('Temperature (°C)', fontsize=9)
                    ax.set_ylabel('Frequency', fontsize=9)
                    ax.grid(True, alpha=0.3, axis='y')
                else:
                    ax.text(0.5, 0.5, 'No valid Temperature data', ha='center', va='center')
            else:
                ax.text(0.5, 0.5, 'No Temperature column found', ha='center', va='center')
        except Exception as e:
            ax.text(0.5, 0.5, f'Error: {str(e)[:30]}', ha='center', va='center')
        
        self.temp_dist_figure.tight_layout()
        self.temp_dist_canvas.draw()
    
    def plot_equipment_types(self, df):
        """Plot equipment type distribution"""
        self.type_figure.clear()
        ax = self.type_figure.add_subplot(111)
        
        try:
            if 'Type' in df.columns and len(df) > 0:
                type_data = df['Type'].dropna()
                if len(type_data) > 0:
                    type_counts = type_data.value_counts()
                    if len(type_counts) > 0:
                        colors = ['#2196F3', '#4CAF50', '#FF9800', '#9C27B0', '#F44336']
                        ax.pie(type_counts.values, labels=type_counts.index, autopct='%1.1f%%', 
                               startangle=90, colors=colors[:len(type_counts)])
                        ax.set_title('Equipment Types', fontsize=10, fontweight='bold')
                    else:
                        ax.text(0.5, 0.5, 'No Type data available', ha='center', va='center')
                else:
                    ax.text(0.5, 0.5, 'No Type data available', ha='center', va='center')
            else:
                ax.text(0.5, 0.5, 'No Type column found', ha='center', va='center')
        except Exception as e:
            ax.text(0.5, 0.5, f'Error: {str(e)[:30]}', ha='center', va='center')
        
        self.type_canvas.draw()


def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    # Show login dialog
    login_dialog = LoginDialog()
    
    if login_dialog.exec_() == QDialog.Accepted:
        token = login_dialog.token
        window = MainWindow(token)
        window.show()
        
        result = app.exec_()
        
        # Clean exit
        plt.close('all')
        return result


if __name__ == "__main__":
    main()