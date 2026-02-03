# Chemical Equipment Visualizer - Desktop Frontend

A professional PyQt5 desktop application for visualizing and analyzing chemical equipment parameters.

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![PyQt5](https://img.shields.io/badge/PyQt5-5.15-green)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7-orange)

## 🎯 Features

### 🔐 Authentication
- **JWT Login System**: Secure authentication with Django backend
- **Skip Login Option**: For testing without authentication
- **Token Management**: Automatic token handling for API requests

### 📊 Dashboard
- **Real-time Statistics**: 
  - Total uploads count
  - Total data points
  - Average temperature
  - Equipment type count
- **Visual Charts**:
  - Temperature trends across uploads
  - Equipment type distribution (pie chart)
- **Auto-refresh**: Keep data up-to-date

### 📤 Upload & Preview
- **File Selection**: Browse and select CSV files
- **Live Preview**: View first 10 rows of dataset before upload
- **Server Upload**: Upload datasets to Django backend
- **Validation**: Automatic file format checking

### 📜 History Management
- **Upload List**: View all previous uploads
- **Dataset Details**: Click to view summary statistics
- **Quick Access**: Switch between datasets easily

### 📈 Advanced Analytics
- **Multiple Visualizations**:
  - Flowrate bar chart analysis
  - Pressure trend line chart
  - Temperature distribution histogram
  - Equipment type pie chart
- **Statistical Summary**: Detailed metrics for each dataset
- **Interactive Charts**: Professional Matplotlib visualizations

## 🖼️ Screenshots

### Login Screen
Clean and simple authentication interface with skip option for testing.

### Dashboard
Real-time statistics cards and dynamic charts showing equipment data trends.

### Upload Interface
File selection with live CSV preview table before uploading to server.

### Analytics View
Comprehensive multi-chart analytics with detailed statistics.

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Running Django backend at `http://127.0.0.1:8000`

### Step 1: Clone or Download

```bash
# If part of main repository
cd chemical-equipment-visualizer/desktop_app

# Or create new directory
mkdir desktop_app
cd desktop_app
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Verify Backend is Running

Make sure your Django backend is running:
```bash
# In backend directory
python manage.py runserver
```

Backend should be accessible at: `http://127.0.0.1:8000`

## 🚀 Usage

### Starting the Application

```bash
python main.py
```

### First Time Setup

1. **Login Screen**:
   - Enter your Django username and password
   - OR click "Skip Login (Testing)" to use without authentication

2. **Dashboard Tab**:
   - View overall statistics
   - See temperature trends
   - Check equipment distribution

3. **Upload Dataset**:
   - Click "Upload Dataset" tab
   - Click "📁 Select CSV File"
   - Preview your data in the table
   - Click "📤 Upload to Server"
   - View success message

4. **View History**:
   - Click "History" tab
   - See all uploaded datasets
   - Click any dataset to view details

5. **Analyze Data**:
   - Click "Analytics" tab
   - View comprehensive charts and statistics
   - Analyze flowrate, pressure, temperature patterns

### CSV File Format

Your CSV file should have these columns:

```csv
Equipment Name,Type,Flowrate,Pressure,Temperature
Pump-1,Pump,120,5.2,110
Compressor-1,Compressor,95,8.4,95
Valve-1,Valve,60,4.1,105
Heat-Exchanger-1,Heat Exchanger,150,6.5,130
```

**Column Descriptions**:
- **Equipment Name**: Unique identifier
- **Type**: Equipment category (Pump, Compressor, Valve, etc.)
- **Flowrate**: Flow rate value
- **Pressure**: Pressure measurement
- **Temperature**: Temperature reading

## 🎨 UI Components

### Tab Navigation
- **Dashboard (📊)**: Overview statistics and trends
- **Upload Dataset (📤)**: File upload and preview
- **History (📜)**: Past uploads and details
- **Analytics (📈)**: Detailed visualizations

### Stat Cards
Color-coded cards showing:
- 🔵 Total Uploads (Blue)
- 🟢 Data Points (Green)
- 🟠 Average Temperature (Orange)
- 🟣 Equipment Types (Purple)

### Charts
- **Line Charts**: Temperature trends, pressure analysis
- **Bar Charts**: Flowrate comparison
- **Pie Charts**: Equipment distribution, type breakdown
- **Histograms**: Temperature distribution

## 🔧 Configuration

### API Endpoints
Edit `main.py` to change backend URL:

```python
BASE_URL = "http://127.0.0.1:8000/api"  # Change this if backend is elsewhere
TOKEN_URL = f"{BASE_URL}/token/"
UPLOADS_URL = f"{BASE_URL}/uploads/"
DASHBOARD_URL = f"{BASE_URL}/dashboard/"
```

### Styling
The application uses custom stylesheets. Modify colors in `MainWindow.__init__()`:

```python
self.setStyleSheet("""
    QPushButton {
        background-color: #2196F3;  /* Change button color */
        ...
    }
""")
```

## 🐛 Troubleshooting

### "Connection Error"
**Problem**: Cannot connect to backend
**Solution**: 
- Ensure Django backend is running at `http://127.0.0.1:8000`
- Check if firewall is blocking connection
- Verify BASE_URL in main.py

### "Invalid Credentials"
**Problem**: Login fails
**Solution**:
- Verify username/password in Django
- Use "Skip Login" for testing
- Create user in Django: `python manage.py createsuperuser`

### "Upload Failed"
**Problem**: CSV upload returns error
**Solution**:
- Check CSV file format matches required columns
- Ensure file is not corrupted
- Verify backend API is accepting uploads

### Charts Not Displaying
**Problem**: Blank charts or errors
**Solution**:
- Ensure matplotlib is installed: `pip install matplotlib`
- Check CSV has required columns
- Upload dataset first before viewing analytics

### PyQt5 Installation Issues

**Windows**:
```bash
pip install PyQt5 --upgrade
```

**macOS**:
```bash
brew install python-tk
pip install PyQt5
```

**Linux**:
```bash
sudo apt-get install python3-pyqt5
pip install PyQt5
```

## 📋 Requirements

```
PyQt5==5.15.9
matplotlib==3.7.1
pandas==2.0.2
requests==2.31.0
numpy==1.24.3
```

## 🔄 Refresh Functionality

- **Auto-refresh**: Dashboard updates when new data is uploaded
- **Manual refresh**: Click "🔄 Refresh" button in header
- **Smart loading**: Only fetches changed data

## 💡 Tips

1. **Use Skip Login**: For quick testing without setting up authentication
2. **Preview Before Upload**: Always check preview table to verify data format
3. **Multiple Datasets**: Upload different datasets to compare trends
4. **Chart Interaction**: Charts are static but optimized for clarity
5. **Large Files**: Application handles large CSV files efficiently with pandas

## 🚀 Advanced Features

### Custom Styling
The application uses Fusion style with custom colors:
- Professional color scheme
- Hover effects on buttons
- Alternating row colors in tables
- Rounded corners and shadows

### Error Handling
- Comprehensive try-catch blocks
- User-friendly error messages
- Connection timeout handling
- File validation

### Performance
- Efficient pandas processing
- Lazy loading for large datasets
- Optimized matplotlib rendering
- Smart caching

## 📝 Future Enhancements

- [ ] Dark mode theme
- [ ] Export charts as images
- [ ] Offline mode with local SQLite
- [ ] Multi-file upload
- [ ] Real-time data streaming
- [ ] Custom chart configuration
- [ ] Data filtering and search
- [ ] Export reports to PDF

## 🤝 Integration with Backend

The desktop app seamlessly integrates with the Django backend:

```
Desktop App          →        Django Backend
-----------                    --------------
Login Request   →    JWT Token
Upload CSV      →    Store in DB + File
Get Dashboard   →    Aggregated Stats
View History    →    List Uploads
Get Analytics   →    Dataset Summary
```

## 📞 Support

For issues or questions:
- Check troubleshooting section
- Review backend logs
- Verify API endpoints are accessible
- Test with sample CSV file

## 👨‍💻 Developer Notes

### Code Structure
```
main.py
├── LoginDialog          # Authentication UI
├── StatCard            # Custom widget for stats
├── MainWindow          # Main application window
│   ├── create_header()
│   ├── create_dashboard_tab()
│   ├── create_upload_tab()
│   ├── create_history_tab()
│   └── create_analytics_tab()
└── Plotting Functions   # Chart generation
```

### Adding New Features
1. Create new tab in `create_*_tab()` method
2. Add API endpoint in configuration
3. Implement data fetching function
4. Create visualization method
5. Connect signals and slots

## 📄 License

Part of Chemical Equipment Visualizer project - MIT License

## 👨‍💻 Author

**Srijan Roy**

---

**Made with ❤️ using PyQt5 and Matplotlib**
