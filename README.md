# SMART PARKING MONITORING SYSTEM

An Arduino-based smart parking monitoring system using an ultrasonic sensor, Flask, SQLite, and a web dashboard.

## 1. Project Overview

This project monitors parking space availability using an HC-SR04 ultrasonic sensor connected to an Arduino Uno. The measured distance determines whether a parking space is AVAILABLE or OCCUPIED.

Sensor data is transferred from the Tinkercad simulation through Tinkercad Serial Bridge to a Flask backend, stored in an SQLite database, and displayed on a web dashboard.

## 2. Technologies Used

- Arduino Uno
- HC-SR04 Ultrasonic Sensor
- Tinkercad
- Tinkercad Serial Bridge
- Python and Flask
- SQLite
- HTML, CSS, and JavaScript

## 3. Project Structure

```text
SMART-PARKING-MONITORING-SYSTEM/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── templates/
    └── index.html
```

## 4. Installation and Usage

### Requirements
- Python 3
- Google Chrome
- Tinkercad account

### Steps

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment.
4. Install the required packages:

```bash
pip install -r requirements.txt
```

5. Run the Flask application:

```bash
python app.py
```

6. Open the dashboard in your browser:

```text
http://127.0.0.1:8081/
```

7. To receive sensor data, run the Tinkercad simulation and configure Tinkercad Serial Bridge to connect to the local Flask server.

## 5. Tinkercad Simulation

Tinkercad is used to simulate the Arduino Uno and ultrasonic sensor circuit.

**Simulation link:** [[Insert Tinkercad share link here](https://www.tinkercad.com/things/fnMEnDSowWG-smart-parking-monitoring-system)]

## 6. Acknowledgements and Credits

This project uses Tinkercad for circuit simulation and Tinkercad Serial Bridge for serial communication between the simulation and the Flask backend.

Additional third-party resources and references will be acknowledged here.
