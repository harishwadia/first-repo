---
name: CSV Dashboard / CRM
description: Converts any CSV file into a live, interactive dashboard and CRM web app accessible across the home WiFi network
---

# 📊 CSV Dashboard / CRM Skill

This skill instantly transforms any CSV file into a **premium, interactive dashboard and CRM web application**, served live on the user's home WiFi network so any device (phone, tablet, laptop) can access it.

## When to Use
- The user provides a CSV file and asks for a dashboard, report, or CRM view.
- The user wants to visualize data from a spreadsheet.
- The user wants to share data with others on their local network.

## How to Use

### Step 1: Identify the CSV File
Confirm the CSV file path with the user. If none exists, create a sample one.

### Step 2: Launch the Dashboard
```bash
cd <project_root>
source venv/bin/activate
pip install -r .agent/skills/csv_dashboard/requirements.txt
python .agent/skills/csv_dashboard/dashboard_server.py --csv <path_to_csv>
```

### Step 3: Share the URL
The server prints two URLs:
- `http://localhost:5050` — for the local machine
- `http://<local_ip>:5050` — for any device on the same WiFi network

Share the second URL with the user. They can open it on their phone or any other device.

### Step 4: Deliver
Provide the user with:
- The local network URL
- A summary of what the dashboard shows (KPI cards, charts, table)

## Features
- **Auto-detected KPI cards** (count, sum, average for numeric columns)
- **Interactive charts** (bar charts for top categories, line charts for time series)
- **Full CRM table** with search, sort, and pagination
- **Dark mode glassmorphism design** with micro-animations
- **Responsive** — works on desktop, tablet, and mobile
- **Real-time** — reload CSV data without restarting
