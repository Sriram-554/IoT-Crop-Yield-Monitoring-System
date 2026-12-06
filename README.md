# IoT-Based Crop Yield Monitoring and Prediction System

**Software Engineering – Project-Based Learning (PBL)**  
**Course:** II Year B.Tech – I Sem (Common to CSE & CSE(AI))  
**Institution:** Vasireddy Venkatadri International Technological University (VVITU)  
**Academic Year:** 2026-27

---

## Project Overview

This repository contains the academic prototype materials for an **IoT-Based Crop Yield Monitoring and Prediction System**. The system combines:

- Field sensing (soil moisture, temperature, humidity, light)
- ESP32 microcontroller + Wi-Fi transmission
- Python Flask backend + MySQL storage
- Web dashboard with live trends and alerts
- Random Forest Regression for yield estimation

> **Important:** This is an academic prototype. Yield estimates are indicative only and do **not** replace agricultural expertise or guarantee actual harvest results.

---

## Live Website

A project showcase website (landing page + simulated dashboard) is included in this repository.

**Open the website locally:**

```bash
# Clone the repo
git clone https://github.com/Sriram-554/IoT-Crop-Yield-Monitoring-System.git
cd IoT-Crop-Yield-Monitoring-System

# Serve with any static server, e.g.:
python -m http.server 8080
# Then open http://localhost:8080
```

You can also enable **GitHub Pages** (Settings → Pages → Deploy from main branch) to host it online.

---

## Repository Structure

```
├── index.html              # Project landing page
├── dashboard.html          # Simulated farm dashboard (Chart.js)
├── css/
│   └── styles.css
├── js/
│   ├── main.js
│   └── dashboard.js
├── code-snippets/
│   ├── esp32_sensor_node.ino   # ESP32 firmware sample
│   ├── flask_api.py            # Flask API sample endpoints
│   ├── train_yield_model.py    # Random Forest training sample
│   └── schema.sql              # MySQL database schema
├── docs/                       # Place for full report & PPT
└── README.md
```

---

## Technology Stack

| Layer            | Technology                                      |
|------------------|-------------------------------------------------|
| Microcontroller  | ESP32                                           |
| Sensors          | Capacitive soil moisture, DHT22, BH1750         |
| Firmware         | Arduino C/C++ (Arduino IDE / PlatformIO)        |
| Backend          | Python Flask                                    |
| Database         | MySQL                                           |
| Frontend         | HTML, CSS, JavaScript, Chart.js                 |
| Machine Learning | Pandas, NumPy, Scikit-learn (Random Forest)     |
| Tools            | VS Code, Postman, Git / GitHub                  |

---

## SDLC Phases Covered

1. **Communication** – Problem statement, stakeholders, requirements, feasibility  
2. **Planning** – Objectives, scope, technology selection, schedule, risks  
3. **Modeling** – Use-case, class, sequence, activity & ER diagrams  
4. **Construction** – Hardware, firmware, backend, database, dashboard, ML  
5. **Testing** – Unit, integration, system, security & model evaluation  
6. **Deployment** – Assembly, configuration, acceptance & maintenance  

---

## Team Members

| Name                        | Registration No.   |
|-----------------------------|--------------------|
| M. Deekshith                | 2025DAMBT11155     |
| M. Naga Deepak              | 2025DAMBT11156     |
| M. Dinesh                   | 2025DAMBT11157     |
| M. Sriram                   | 2025DAMBT11158     |
| M. Kavya                    | 2025DAMBT11159     |
| P. Pavan Manohar Surya      | 2026DAIBT2L015     |

**Guide:** Dr. Mahammad Firose Shaik, Associate Professor, Dept. of CSE & AI

---

## How to Use the Code Snippets

### 1. ESP32 Firmware
1. Install Arduino IDE or PlatformIO.
2. Install libraries: DHT sensor library, BH1750, ArduinoJson.
3. Update Wi-Fi credentials, server IP and device API key in `esp32_sensor_node.ino`.
4. Upload to ESP32 and open Serial Monitor.

### 2. Flask Backend
```bash
pip install flask flask-cors mysql-connector-python joblib scikit-learn numpy
# Configure DB credentials via environment variables or edit the file
python flask_api.py
```

### 3. Database
```bash
mysql -u root -p < code-snippets/schema.sql
```

### 4. Train Model
```bash
python code-snippets/train_yield_model.py
# Replace synthetic data with a real labelled dataset before claiming accuracy.
```

---

## Required Materials (as per course instruction)

| Item                          | Status / Location                          |
|-------------------------------|--------------------------------------------|
| PBL Project Documentation     | Place the full report (DOCX/PDF) in `/docs` |
| Project Presentation (PPT)    | Place the PPTX in `/docs`                  |
| Source Code Snippets          | `/code-snippets`                           |
| APIs developed / used         | Sample Flask API in `code-snippets/flask_api.py` |

---

## Disclaimer

- Sensor readings and yield values shown on the dashboard are **simulated** for demonstration.
- Model metrics must be reported only after training and evaluating on a real, documented dataset.
- The system does not perform automatic irrigation control or provide guaranteed yield forecasts.

---

## License

This project is developed for academic purposes under the Software Engineering laboratory at VVITU.  
All rights reserved by the project team and the institution.
