from flask import Flask, render_template, jsonify
import numpy as np
import plotly.express as px
from scipy.fft import fft  

app = Flask(__name__)

# Sample vibration data will need to get this working with live data
time = np.linspace(0, 2, 1000)
vibration_data = np.sin(2 * np.pi * 6 * time)  

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/get_waveform_data')
def get_waveform_data():
    # Return the vibration waveform data as JSON
    return jsonify({'time': time.tolist(), 'vibration_data': vibration_data.tolist()})

@app.route('/get_fft_data')
def get_fft_data():
    # Calculate the FFT of the vibration data
    fft_result = fft(vibration_data)
    
    # Calculate the frequency axis
    frequency = np.fft.fftfreq(len(fft_result), d=(time[1]-time[0]))
    
    # Return the FFT data as JSON
    return jsonify({'frequency': frequency.tolist(), 'fft_result': np.abs(fft_result).tolist()})

if __name__ == '__main__':
    app.run(debug=True)