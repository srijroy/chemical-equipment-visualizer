
# Chemical Equipment Parameter Visualizer

A hybrid Web + Desktop application for uploading, analyzing, and visualizing chemical equipment datasets using a common Django backend.

This project allows users to upload CSV datasets containing equipment parameters and view analytics through charts and summaries.

---

## Project Overview

The application consists of:

- Django REST backend
- React web frontend
- PyQt5 desktop frontend (optional module)
- CSV data analytics using Pandas
- Dashboard visualization with charts
- Dataset history management

Both Web and Desktop applications use the same backend API.

---

## Key Features

### CSV Upload
Users can upload CSV files containing equipment data.

### Dashboard Analytics
Displays:
- Total uploads
- Total data points
- Equipment distribution
- Temperature trends
- Recent uploads

### Dataset Preview
Users can preview uploaded datasets.

### Summary Statistics
Backend calculates:
- Total equipment
- Average flowrate
- Average pressure
- Average temperature
- Equipment type distribution

### History Management
Stores and displays recent datasets.

### Authentication
JWT-based authentication for API access.

---

## Tech Stack

### Backend
- Python
- Django
- Django REST Framework
- Pandas
- SQLite
- JWT Authentication

### Web Frontend
- React.js
- Axios
- Recharts
- TailwindCSS
- Vite

### Desktop Frontend
- PyQt5
- Matplotlib
- Requests

---

## Project Structure (As in Submission)

```

project-root/
│
├── backend/
│   ├── api/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   │
│   ├── backend/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   │
│   ├── media/
│   │   └── uploads/
│   │
│   ├── venv/
│   ├── db.sqlite3
│   ├── manage.py
│   └── requirements.txt
│
├── web-frontend/
│   ├── node_modules/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── App.jsx
│   │
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── postcss.config.js
│
└── README.md

````

---

## Installation Guide

### Backend Setup

1. Navigate to backend folder:

```bash
cd backend
````

2. Create virtual environment:

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Apply migrations:

```bash
python manage.py migrate
```

5. Run backend:

```bash
python manage.py runserver
```

Backend runs at:

```
http://127.0.0.1:8000
```

---

### Web Frontend Setup

1. Navigate to frontend:

```bash
cd web-frontend
```

2. Install packages:

```bash
npm install
```

3. Run development server:

```bash
npm run dev
```

Frontend runs at:

```
http://localhost:5173
```

---

## Usage Flow

1. Login to application.
2. Upload CSV dataset.
3. Dataset is processed by backend.
4. Dashboard updates analytics.
5. View charts and summaries.
6. Review recent uploads.

---

## API Endpoints

| Method   | Endpoint                     | Description            |
| -------- | ---------------------------- | ---------------------- |
| POST     | `/api/token/`                | Login                  |
| POST     | `/api/token/refresh/`        | Refresh token          |
| GET/POST | `/api/uploads/`              | Upload & list datasets |
| GET      | `/api/uploads/{id}/preview/` | Preview dataset        |
| GET      | `/api/dashboard/`            | Dashboard stats        |
| GET      | `/api/uploads/{id}/summary/` | Dataset summary        |

---

## Sample CSV Format

CSV must include:

```
Equipment Name,Type,Flowrate,Pressure,Temperature
Pump-1,Pump,120,5.2,110
Compressor-1,Compressor,95,8.4,95
Valve-1,Valve,60,4.1,105
HeatExchanger-1,HeatExchanger,150,6.2,130
```

Columns:

* Equipment Name
* Type
* Flowrate
* Pressure
* Temperature

---

## Future Improvements

* PDF report export
* Advanced analytics
* Real-time updates
* Docker deployment
* Multi-user roles

---

## Author

**Srijan Roy**

Email: **[srijanroywakanda@gmail.com](mailto:srijanroywakanda@gmail.com)**

---

## License

This project is developed for internship screening and academic demonstration purposes.


