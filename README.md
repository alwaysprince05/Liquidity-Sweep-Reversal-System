# Liquidity Sweep Reversal Trading System

## Overview
This project is a quantitative trading dashboard that detects liquidity sweeps (fake breakouts) and trades reversals, inspired by Smart Money Concepts (SMC). It has been transformed into a modern, SaaS-grade web application featuring a highly interactive dashboard.

## Key Features
- **Automated Detection**: Identifies liquidity zones (support/resistance) and fake breakouts (sweeps).
- **Quantitative Strategy**: Executes reversal trades with systematic risk/reward logic.
- **Premium Dashboard UI**: Dark-mode, glassmorphism design for a professional look.
- **Interactive Visualizations**: 
  - Dynamic Candlestick charts with automated support/resistance plotting.
  - Sweep annotations mapping exact market entry points.
  - Interactive Equity Area charts tracking account growth.
- **Trade History**: Data tables detailing entry, target, and PnL for each setup.

## Technology Stack
- **Backend**: Python, FastAPI, Pandas, NumPy (Data processing & algorithmic detection).
- **Frontend**: Vite, React, Recharts, ApexCharts (Interactive Data Visualization).

## How to Run locally

1. **Install Backend Dependencies** (Requires Python 3.10+):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r backend/requirements.txt
   ```

2. **Install Frontend Dependencies**:
   ```bash
   cd frontend
   npm install
   cd ..
   ```

3. **Start the System**:
   You can run both the backend and frontend simultaneously using the provided script:
   ```bash
   chmod +x run.sh
   ./run.sh
   ```
   * The FastAPI backend will start on `http://localhost:8000`.
   * The Vite React frontend will start on `http://localhost:5173`. Open this URL in your browser to view the dashboard.

## License
MIT License - Copyright (c) 2026 princemaurya.
