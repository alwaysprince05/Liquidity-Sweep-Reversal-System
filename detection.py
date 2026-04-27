import pandas as pd

def detect_sweeps(df, resistance_levels, support_levels, lookahead=3):
    """
    Detect sweeps above resistance and below support, then reversal.
    Returns list of sweep signals: {'type': 'buy'/'sell', 'index': idx, 'price': price}
    """
    sweeps = []
    for idx, level in resistance_levels:
        # Sweep above resistance
        if idx+1 < len(df) and df['High'].iloc[idx+1] > level:
            # Reversal: close below resistance within lookahead
            for j in range(1, lookahead+1):
                if idx+j < len(df) and df['Close'].iloc[idx+j] < level:
                    sweeps.append({'type': 'sell', 'index': idx+j, 'price': df['Close'].iloc[idx+j], 'zone': level})
                    break
    for idx, level in support_levels:
        # Sweep below support
        if idx+1 < len(df) and df['Low'].iloc[idx+1] < level:
            # Reversal: close above support within lookahead
            for j in range(1, lookahead+1):
                if idx+j < len(df) and df['Close'].iloc[idx+j] > level:
                    sweeps.append({'type': 'buy', 'index': idx+j, 'price': df['Close'].iloc[idx+j], 'zone': level})
                    break
    return sweeps
