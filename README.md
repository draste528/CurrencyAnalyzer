# Currency Analyzer (NBRB)

A functional desktop tool built with **Python 3.13** that provides a convenient interface for monitoring currency dynamics relative to the Belarusian Ruble (BYN).



## Key Features
- **Live Data:** Fetches official rates directly from the National Bank of the Republic of Belarus.
- **Flexible Analysis:** Choose between 7, 30, or 90-day windows.
- **Multi-Currency Support:** Toggle analysis for USD, EUR, RUB, and CNY.
- **Visual Insights:** Generates interactive line charts using Matplotlib.
- **Statistics:** Calculates average, minimum, maximum rates and percentage volatility.

## Preview
### Interface
![App Interface](screenshots/app_window.png)

### Data Visualization
![Chart Result](screenshots/chart_result.png)



## Tech Stack
- **Language:** Python 3.13
- **GUI:** Tkinter
- **Data:** Pandas, NumPy
- **Visuals:** Matplotlib
- **API Requests:** Requests

## How to Install and Run
1. Clone the repo: `git clone https://github.com/YOUR_USERNAME/currency-analyzer-nbrb.git`
2. Create virtual environment: `python -m venv .venv`
3. Activate it: `.\.venv\Scripts\Activate.ps1`
4. Install dependencies: `pip install -r requirements.txt`
5. Start the app: `python main.py`

## Project Logic
1. **Fetch:** Requests JSON data from NBRB API for specific currency IDs.
2. **Process:** Pandas cleans the data and calculates the percentage change from the start of the period.
3. **Analyze:** The "Stability" is defined by the absolute smallest percentage change (the currency closest to its initial value).
4. **Display:** Matplotlib renders a time-series plot.

---
*Created as a Python development practice project.*