
# Telecom Network Performance Analyser (TNPA)

An interactive telecommunications network performance
analysis application developed using Python, Pandas
and Streamlit.

## Project Overview

This independent engineering project was inspired by
my practical exposure to telecommunications network
operations during my internship at Reliance Jio.

The application analyses simulated RF network
measurements, identifies potential performance issues
and recommends engineering troubleshooting actions.

## Features

- Automated RF fault detection
- RSRP, SINR, PRB and throughput analysis
- Network performance KPI dashboard
- Frequency band filtering
- Interactive performance visualisations
- CSV file upload and analysis
- Input data validation
- Engineering troubleshooting recommendations
- Downloadable network performance reports
- Automated diagnostic tests

## Technical Stack

- Python
- Pandas
- Streamlit
- Git and GitHub

## Diagnostic Categories

| Category | Description |
|---|---|
| Healthy | No configured diagnostic rule triggered |
| Coverage | Weak received signal strength |
| Interference | Poor signal quality |
| Congestion | High resource utilisation and low throughput |
| Other bottleneck | Potential non-RF performance issue |

## Running the Application

Install the required dependencies:

    pip install -r requirements.txt

Launch the dashboard:

    python -m streamlit run app.py

Run the diagnostic tests:

    python main.py

## Future Development

- Geographical cell site visualisation
- Backhaul network topology simulation
- Network link failure and rerouting simulation
- Historical KPI analysis
- Network operations centre simulation

## Disclaimer

This is an independent educational project using
synthetic network data. It does not use proprietary
Reliance Jio data, systems or internal configurations.

Diagnostic thresholds are illustrative and do not
establish confirmed network fault root causes.

## Author

Arya Srinivas

Electrical and Computer Systems Engineering

Monash University
