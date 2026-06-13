# 🌍 IoT Air Quality & Pollution Monitoring Dashboard

## 📌 Overview

The IoT Air Quality & Pollution Monitoring Dashboard is a Streamlit-based web application designed to monitor environmental conditions and visualize Air Quality Index (AQI) data in real time. The system simulates IoT sensor readings for AQI, temperature, and humidity, classifies pollution levels, generates alerts, stores historical records, and provides interactive visual analytics.

This project demonstrates how IoT monitoring systems can be integrated with data visualization technologies to support environmental awareness, smart city initiatives, and pollution management.

---

## 🎯 Problem Statement

Air pollution is one of the most significant environmental challenges affecting public health worldwide. Continuous monitoring of air quality is essential for identifying hazardous conditions and enabling timely preventive actions.

This project aims to develop an IoT-inspired monitoring dashboard that tracks environmental parameters, classifies pollution levels, visualizes trends, and stores historical data for analysis.

---

## 🚀 Features

* Real-Time AQI Monitoring
* Temperature Monitoring
* Humidity Monitoring
* Pollution Level Classification
* Alert Generation System
* Automatic CSV Data Logging
* Interactive Plotly Charts
* Auto-Refresh Functionality
* Downloadable CSV Reports
* User-Friendly Streamlit Interface

---

## 🛠️ Technologies Used

| Technology | Purpose              |
| ---------- | -------------------- |
| Python     | Core Development     |
| Streamlit  | Web Dashboard        |
| Pandas     | Data Processing      |
| NumPy      | Numerical Operations |
| Plotly     | Interactive Charts   |
| CSV        | Data Storage         |

---

## 📂 Project Structure

```text
IoT-Air-Quality-Pollution-Monitoring-Dashboard
│
├── data
│   └── air_quality_log.csv
│
├── images
│   ├── image1.png
│   ├── image2.png
│   ├── image3.png
│   ├── image4.png
│   ├── image5.png
│   ├── image6.png
│   ├── image7.png
│   └── image8.png
│
├── outputs
│
├── app.py
├── simulator.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ System Workflow

```text
Virtual Sensor Data
        ↓
AQI Calculation & Classification
        ↓
Alert Generation
        ↓
CSV Data Logging
        ↓
Interactive Dashboard
        ↓
Trend Visualization
```

---

## 🌡️ Air Quality Categories

| AQI Range | Category  |
| --------- | --------- |
| 0 - 50    | Good      |
| 51 - 100  | Moderate  |
| 101 - 200 | Poor      |
| Above 200 | Hazardous |

---

## 📊 Dashboard Components

### AQI Monitoring

Displays real-time Air Quality Index values and pollution status.

### Temperature Tracking

Monitors environmental temperature conditions.

### Humidity Monitoring

Displays current humidity percentage.

### Alert System

Generates visual alerts whenever pollution levels exceed safe limits.

### Data Logging

Stores sensor readings automatically into CSV files for future analysis.

### Visualization

Provides interactive charts for AQI, temperature, and humidity trends.

---

## 📸 Project Screenshots

### Dashboard Overview

![Dashboard](images/image1.png)

### AQI Metrics

![AQI Metrics](images/image2.png)

### Pollution Alert

![Pollution Alert](images/image3.png)

### Recent Records Table

![Records](images/image4.png)

### AQI Trend Chart

![AQI Chart](images/image5.png)

### Temperature Trend

![Temperature Chart](images/image6.png)

### Humidity Trend

![Humidity Chart](images/image7.png)

### CSV Report / Project Structure

![CSV Report](images/image8.png)

---

## ▶️ Installation

Clone Repository

```bash
git clone https://github.com/yourusername/IoT-Air-Quality-Pollution-Monitoring-Dashboard.git
```

Move into Project Directory

```bash
cd IoT-Air-Quality-Pollution-Monitoring-Dashboard
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

### Windows

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run Application

```bash
streamlit run app.py
```

---

## 📈 Sample Output

```text
AQI: 185
Temperature: 32°C
Humidity: 68%
Status: Poor
```

---

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

* IoT-Based Environmental Monitoring
* Dashboard Development using Streamlit
* Real-Time Data Simulation
* Data Logging and Report Generation
* Interactive Data Visualization
* GitHub Project Documentation
* Environmental Data Analysis

---

## 🔮 Future Enhancements

* ESP32 Hardware Integration
* MQ135 Air Quality Sensor Integration
* DHT11/DHT22 Sensor Support
* MQTT Communication
* ThingSpeak Dashboard Integration
* Email & SMS Alerts
* PDF Report Generation
* Cloud Database Storage
* Predictive Air Quality Analytics

---

## 💼 Applications

* Smart Cities
* Pollution Monitoring Systems
* Educational Projects
* Environmental Research
* Industrial Safety Monitoring
* Smart Home Automation
* Public Health Awareness Systems

---

## 👨‍💻 Author

S.Hemalatha
Developed as an IoT and Data Visualization project using Python, Streamlit, Plotly, and Pandas.

If you found this project useful, consider giving the repository a ⭐ on GitHub.
