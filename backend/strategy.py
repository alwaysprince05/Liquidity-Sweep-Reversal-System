import pandas as pd
import numpy as np

def run_strategy(df, sweeps, rr=2.0):
    """
    Execute trades based on sweep signals. Fixed RR exit or range midpoint.
    Returns trades list and equity curve.
    """
    trades = []
    equity = [1.0]
    for signal in sweeps:
        entry_idx = signal['index']
        entry_price = signal['price']
        zone = signal['zone']
        if signal['type'] == 'sell':
            stop = max(df['High'].iloc[entry_idx-2:entry_idx+1])
            target = entry_price - rr * (stop - entry_price)
            for i in range(entry_idx+1, len(df)):
                if df['High'].iloc[i] >= stop:
                    pnl = -1
                    break
                if df['Low'].iloc[i] <= target:
                    pnl = rr
                    break
            else:
                pnl = (df['Close'].iloc[-1] - entry_price) / (stop - entry_price)
        else:
            stop = min(df['Low'].iloc[entry_idx-2:entry_idx+1])
            target = entry_price + rr * (entry_price - stop)
            for i in range(entry_idx+1, len(df)):
                if df['Low'].iloc[i] <= stop:
                    pnl = -1
                    break
                if df['High'].iloc[i] >= target:
                    pnl = rr
                    break
            else:
                pnl = (df['Close'].iloc[-1] - entry_price) / (entry_price - stop)
        trades.append({'type': signal['type'], 'entry': entry_price, 'stop': stop, 'target': target, 'pnl': pnl, 'entry_idx': entry_idx})
        equity.append(equity[-1] * (1 + pnl * 0.01))
    return trades, equity

def performance_summary(trades):
    win_trades = [t for t in trades if t['pnl'] > 0]
    loss_trades = [t for t in trades if t['pnl'] <= 0]
    win_rate = len(win_trades) / len(trades) if trades else 0
    returns = (np.prod([1 + t['pnl']*0.01 for t in trades]) - 1) * 100
    equity_curve = np.cumprod([1 + t['pnl']*0.01 for t in trades])
    drawdown = np.max(np.maximum.accumulate(equity_curve) - equity_curve)
    return {'win_rate': win_rate, 'returns': returns, 'drawdown': drawdown}
