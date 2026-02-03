from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QFrame, QGridLayout, QPushButton)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure

class DashboardWidget(QWidget):
    def __init__(self, api_client):
        super().__init__()
        self.api_client = api_client
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        
        header = QHBoxLayout()
        title = QLabel('Dashboard Overview')
        title.setFont(QFont('Segoe UI', 24, QFont.Bold))
        header.addWidget(title)
        
        refresh_btn = QPushButton('Refresh')
        refresh_btn.setFixedSize(100, 40)
        refresh_btn.clicked.connect(self.load_data)
        header.addWidget(refresh_btn)
        header.addStretch()
        layout.addLayout(header)
        
        self.stats_layout = QGridLayout()
        self.stats_layout.setSpacing(20)
        layout.addLayout(self.stats_layout)
        
        charts_layout = QHBoxLayout()
        charts_layout.setSpacing(20)
        
        self.bar_chart = MatplotlibCanvas(self, width=6, height=4)
        charts_layout.addWidget(self.create_chart_card('Equipment Distribution', self.bar_chart))
        
        self.pie_chart = MatplotlibCanvas(self, width=6, height=4)
        charts_layout.addWidget(self.create_chart_card('Equipment Breakdown', self.pie_chart))
        
        layout.addLayout(charts_layout, 1)
        
    def create_chart_card(self, title, chart):
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                border: 1px solid #e5e7eb;
            }
        """)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(20, 20, 20, 20)
        
        title_label = QLabel(title)
        title_label.setFont(QFont('Segoe UI', 14, QFont.Bold))
        card_layout.addWidget(title_label)
        card_layout.addWidget(chart)
        
        return card
        
    def create_stat_card(self, title, value):
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                border: 1px solid #e5e7eb;
                padding: 20px;
            }
        """)
        layout = QVBoxLayout(card)
        
        title_label = QLabel(title)
        title_label.setFont(QFont('Segoe UI', 10))
        title_label.setStyleSheet('color: #6b7280;')
        layout.addWidget(title_label)
        
        value_label = QLabel(str(value))
        value_label.setFont(QFont('Segoe UI', 28, QFont.Bold))
        value_label.setStyleSheet('color: #1f2937;')
        layout.addWidget(value_label)
        
        return card
        
    def load_data(self):
        try:
            for i in reversed(range(self.stats_layout.count())): 
                self.stats_layout.itemAt(i).widget().setParent(None)
            
            dashboard = self.api_client.get_dashboard()
            equipment_stats = self.api_client.get_equipment_stats()
            
            stats = [
                ('Total Uploads', dashboard.get('total_uploads', 0)),
                ('Total Records', dashboard.get('total_records', 0)),
                ('Avg Flowrate', f"{dashboard.get('avg_flowrate', 0):.2f}"),
                ('Avg Pressure', f"{dashboard.get('avg_pressure', 0):.2f}"),
                ('Avg Temperature', f"{dashboard.get('avg_temperature', 0):.2f}"),
            ]
            
            for idx, (title, value) in enumerate(stats):
                card = self.create_stat_card(title, value)
                self.stats_layout.addWidget(card, 0, idx)
            
            if equipment_stats:
                types = [s['equipment_type'] for s in equipment_stats]
                counts = [s['count'] for s in equipment_stats]
                
                self.bar_chart.axes.clear()
                self.bar_chart.axes.bar(types, counts, color='#3b82f6')
                self.bar_chart.axes.set_ylabel('Count')
                self.bar_chart.axes.tick_params(axis='x', rotation=45)
                self.bar_chart.draw()
                
                self.pie_chart.axes.clear()
                self.pie_chart.axes.pie(counts, labels=types, autopct='%1.1f%%', startangle=90)
                self.pie_chart.draw()
                
        except Exception as e:
            print(f"Error loading dashboard: {e}")

class MatplotlibCanvas(FigureCanvasQTAgg):
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        fig = Figure(figsize=(width, height), dpi=dpi, facecolor='white')
        self.axes = fig.add_subplot(111)
        super().__init__(fig)