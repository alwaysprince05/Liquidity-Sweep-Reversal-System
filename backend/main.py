import pandas as pd
from zones import find_liquidity_zones
from detection import detect_sweeps
from strategy import run_strategy, performance_summary
from visualization import plot_trades

def load_data(path):
    df = pd.read_csv(path)
    # Ensure numeric columns are float
    for col in ['Open', 'High', 'Low', 'Close', 'Volume']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    return df

def main():
    df = load_data('ohlc.csv')  # Replace with your data file
    # Tune detection for small sample
    resistance, support = find_liquidity_zones(df, window=2, tolerance=0.5)
    sweeps = detect_sweeps(df, resistance, support, lookahead=2)
    trades, equity = run_strategy(df, sweeps)
    perf = performance_summary(trades)
    print('Performance Summary:', perf)
    plot_trades(df, resistance, support, sweeps, trades, equity)

if __name__ == '__main__':
    main()
