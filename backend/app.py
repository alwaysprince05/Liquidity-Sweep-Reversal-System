from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import numpy as np
import math

from zones import find_liquidity_zones
from detection import detect_sweeps
from strategy import run_strategy, performance_summary

app = FastAPI(title="Liquidity Sweep Reversal API")

# Allow all CORS for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def load_data(path):
    df = pd.read_csv(path)
    for col in ['Open', 'High', 'Low', 'Close', 'Volume']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    return df

def clean_float(val):
    if pd.isna(val) or math.isnan(val) or math.isinf(val):
        return 0.0
    return float(val)

@app.get("/api/analyze")
def analyze():
    df = load_data('ohlc.csv')
    
    # Tuned same as main.py
    resistance, support = find_liquidity_zones(df, window=2, tolerance=0.5)
    sweeps = detect_sweeps(df, resistance, support, lookahead=2)
    trades, equity = run_strategy(df, sweeps)
    perf = performance_summary(trades)
    
    ohlc_data = []
    for i, row in df.iterrows():
        ohlc_data.append({
            "x": i,
            "y": [
                clean_float(row['Open']),
                clean_float(row['High']),
                clean_float(row['Low']),
                clean_float(row['Close'])
            ]
        })
        
    res_list = [{"index": int(r[0]), "level": clean_float(r[1])} for r in resistance]
    sup_list = [{"index": int(s[0]), "level": clean_float(s[1])} for s in support]
    
    sweeps_out = []
    for s in sweeps:
        sweeps_out.append({
            "type": s['type'],
            "index": int(s['index']),
            "price": clean_float(s['price']),
            "zone": clean_float(s['zone'])
        })
        
    trades_out = []
    for t in trades:
        trades_out.append({
            "type": t['type'],
            "entry": clean_float(t['entry']),
            "stop": clean_float(t['stop']),
            "target": clean_float(t['target']),
            "pnl": clean_float(t['pnl']),
            "entry_idx": int(t['entry_idx'])
        })
        
    equity_out = [clean_float(e) for e in equity]
    
    perf_out = {
        "win_rate": clean_float(perf['win_rate']),
        "returns": clean_float(perf['returns']),
        "drawdown": clean_float(perf['drawdown'])
    }
    
    return {
        "ohlc": ohlc_data,
        "resistance": res_list,
        "support": sup_list,
        "sweeps": sweeps_out,
        "trades": trades_out,
        "equity": equity_out,
        "performance": perf_out
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
