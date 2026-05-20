# ISS Overhead Notifier (Python Automation Project)

This Python project uses APIs and email automation to notify the user when the International Space Station (ISS) is overhead during nighttime. It combines real-time ISS tracking, sunrise/sunset data, and SMTP email alerts to create an automated sky-watching system.

---

## 📌 Features

- Tracks real-time ISS position using API
- Checks if ISS is near the user’s location
- Detects night time using sunrise/sunset API
- Sends email alert when conditions are met
- Runs continuously with time-based checking
- Fully automated monitoring system

---

## 🛠 Technologies Used

- Python 3
- requests module
- smtplib
- datetime module
- time module
- Open Notify API
- Sunrise-Sunset API

---

## 📂 Project Structure

```text
Project/
│
├── main.py
└── README.md


▶️ How It Works
Fetches ISS current location from API.
Checks if ISS is within 5 degrees of user location.
Checks if it is currently night time.
If both conditions are true, sends email alert.
Repeats check every 60 seconds.


⚠️ Important Notes
Ensure stable internet connection for API calls.
Use Gmail App Password for SMTP login.
Keep script running continuously for alerts.


🚀 How to Run
python main.py
