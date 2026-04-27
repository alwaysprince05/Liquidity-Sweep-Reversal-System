# Liquidity Sweep Reversal Trading System (Smart Money Concept)

## dev/creator: princemaurya

This project is a Python-based trading system that detects liquidity sweeps (fake breakouts) and trades reversals, inspired by Smart Money Concepts (SMC) in technical analysis.

---

## What is this project about?

- **Goal:**
  - Identify liquidity zones (equal highs/lows)
  - Detect sweeps (fake breakouts above resistance or below support)
  - Enter reversal trades after sweeps
  - Visualize trades, sweeps, and performance with clear, annotated charts (including 3D view)

- **Features:**
  - OHLC data analysis
  - Automated detection of support/resistance and sweeps
  - Trade simulation with fixed risk/reward
  - Performance metrics: win rate, returns, drawdown
  - 3D and 2D visualizations

- **Technologies:**
  - Python 3.10+
  - pandas, numpy, matplotlib

---

## How to fork and run

1. **Fork this repository** on GitHub (click the "Fork" button at the top right).
2. **Clone your fork** to your local machine:
   ```bash
   git clone https://github.com/YOUR_USERNAME/Liquidity-Sweep-Reversal-System.git
   ```
3. **Install dependencies**:
   ```bash
   pip install pandas numpy matplotlib
   ```
4. **Add your OHLC data** as `ohlc.csv` (or use the sample provided).
5. **Run the system**:
   ```bash
   python main.py
   ```
6. **View results**: Annotated charts and performance summary will display.

---

## Relevant Wikipedia Links

- [Support and resistance](https://en.wikipedia.org/wiki/Support_and_resistance)
- [Stop hunting](https://en.wikipedia.org/wiki/Stop_hunting)
- [Technical analysis](https://en.wikipedia.org/wiki/Technical_analysis)
- [Risk management](https://en.wikipedia.org/wiki/Risk_management)
- [Backtesting](https://en.wikipedia.org/wiki/Backtesting)

---

Happy trading!
