# 🌦️ Weather Forecast Desktop Application

A clean and interactive **Weather Forecast Application** built using **Python and Tkinter**.  
This project demonstrates API integration, GUI development, data visualization, and error handling by fetching real-time and forecast weather data from **OpenWeatherMap**.

---

## 📌 Features

- **City-Based Weather Search**  
  Fetches real-time weather data by entering any city name.

- **Current Weather Details**
  - Temperature (°C / °F)
  - Weather condition
  - Humidity percentage
  - Wind speed

- **5-Day Forecast (Average Temperature)**  
  Calculates and displays daily average temperatures from 3-hour interval data.

- **Unit Toggle (°C / °F)**  
  Instantly switch between Metric and Imperial units.

- **Graphical Visualization**  
  Displays a line graph of daily average temperatures using Matplotlib.

- **Input Validation**
  - Prevents empty or invalid city names
  - Handles incorrect API responses gracefully

- **Error Handling**
  - Network errors
  - City not found
  - API failures

- **Clean GUI**
  - Simple and intuitive Tkinter interface
  - Fixed window size for consistent layout

---

## 🗂 Project Structure
```text
Weather-App
├─ app.py # Main application script
└─ README.md # Project documentation
```


---

## 🌐 APIs Used

- **OpenWeatherMap API**
  - Current Weather Data API
  - 5-Day / 3-Hour Forecast API

> You must have a valid OpenWeatherMap API key to run this project.

---

## 🔍 Application Logic

### 1. User Input
- User enters a city name in the input field.
- Input is validated before making API requests.

### 2. Current Weather Fetch
- Calls the `/weather` endpoint.
- Extracts temperature, condition, humidity, and wind speed.

### 3. Forecast Processing
- Calls the `/forecast` endpoint.
- Groups temperature values by date.
- Calculates average temperature per day (up to 5 days).

### 4. Data Visualization
- Uses **Matplotlib** to plot daily average temperatures.
- Displays temperature trends clearly in a line graph.

### 5. Unit Conversion
- Toggles between Metric (°C) and Imperial (°F).
- Refreshes displayed data automatically.

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/nishankkhadpe7-afk/Weather-App.git
cd Weather-App
```

### 2. Create a Virtual Environment

```text
python -m venv venv
```
Activate the environment:

Windows
```text
venv\Scripts\activate
```

Linux / macOS
```text
source venv/bin/activate
```

### 3. Install Dependencies
```text
pip install requests matplotlib
```

Tkinter is included by default with standard Python installations.

### 4. Configure API Key

Open main.py and replace:
```text
API_KEY = "your_api_key_here"
```
with your OpenWeatherMap API key.

### 5. Run the Application
```text
python main.py
```

## 🛠 Technologies Used

- Python 3.x – Core programming language

- Tkinter – GUI development

- Requests – API communication

- Matplotlib – Data visualization

- Collections (defaultdict) – Forecast data grouping

## 🚀 Learning Outcomes

- By building this project, you gain experience in:

- GUI development using Tkinter widgets and layout management

- REST API consumption and JSON parsing

- Error handling and input validation

- Data aggregation and statistical averaging

- Visualizing real-world data using Matplotlib

- Writing maintainable and readable Python code