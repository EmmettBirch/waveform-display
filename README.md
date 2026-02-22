# Vibration Waveform Viewer

A Flask web app that generates a sine wave and displays it as an interactive waveform graph, with an option to view the frequency spectrum via FFT.

## What It Does

- Generates a 6 Hz sine wave over 2 seconds (1000 samples)
- Displays the waveform as an interactive Plotly line chart (time vs amplitude)
- "Plot FFT" button calculates and displays the frequency spectrum using scipy's FFT

## Tech Stack

- **Backend:** Flask, NumPy, SciPy
- **Frontend:** Plotly.js
- **Data format:** JSON served via REST endpoints

## Endpoints

| Route | Description |
|-------|-------------|
| `/` | Main page with waveform plot |
| `/get_waveform_data` | Returns time and amplitude arrays as JSON |
| `/get_fft_data` | Returns frequency and FFT magnitude arrays as JSON |

## Setup

```bash
pip install flask numpy scipy plotly
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

## To Do

- [ ] Add CSV file upload so users can import their own waveform data
- [ ] Parse CSV columns for time and amplitude values
- [ ] Display uploaded waveform with Plotly (replace hardcoded sine wave)
- [ ] Run FFT on uploaded data and display frequency spectrum
- [ ] Add file validation and error handling for bad CSV formats
- [ ] Deploy to a web host (e.g. Render, Railway, or PythonAnywhere)
- [ ] Add a `requirements.txt` for deployment
