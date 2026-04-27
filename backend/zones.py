import pandas as pd
import numpy as np

def find_liquidity_zones(df, window=20, tolerance=0.0005):
    """
    Identify equal highs (resistance) and equal lows (support) as liquidity zones.
    Returns two lists: resistance_levels, support_levels
    """
    resistance_levels = []
    support_levels = []
    for i in range(window, len(df)-window):
        high_slice = df['High'].iloc[i-window:i+window]
        low_slice = df['Low'].iloc[i-window:i+window]
        high = df['High'].iloc[i]
        low = df['Low'].iloc[i]
        if np.sum(np.abs(high_slice - high) < tolerance) >= 2:
            resistance_levels.append((i, high))
        if np.sum(np.abs(low_slice - low) < tolerance) >= 2:
            support_levels.append((i, low))
    return resistance_levels, support_levels
