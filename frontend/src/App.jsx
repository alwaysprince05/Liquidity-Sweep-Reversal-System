import React, { useEffect, useState } from 'react';
import axios from 'axios';
import Chart from 'react-apexcharts';
import {
  XAxis, YAxis, CartesianGrid, Tooltip as RechartsTooltip, ResponsiveContainer, AreaChart, Area
} from 'recharts';
import { Activity, TrendingUp, AlertTriangle, RefreshCw } from 'lucide-react';
import './index.css';

function App() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    setLoading(true);
    try {
      const response = await axios.get('http://localhost:8000/api/analyze');
      setData(response.data);
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', height: '100vh', width: '100%' }}>
        <RefreshCw style={{ animation: 'spin 1s linear infinite' }} size={48} color="#3b82f6" />
        <style>{`@keyframes spin { 100% { transform: rotate(360deg); } }`}</style>
      </div>
    );
  }

  if (!data) return <div style={{ color: 'white', padding: '20px' }}>Failed to load data. Make sure backend is running.</div>;

  const { ohlc, performance, resistance, support, sweeps, trades, equity } = data;

  const chartOptions = {
    chart: {
      type: 'candlestick',
      background: 'transparent',
      toolbar: { show: true },
      animations: { enabled: false }
    },
    theme: { mode: 'dark' },
    xaxis: {
      type: 'numeric',
      labels: {
        style: { colors: '#94a3b8' },
        formatter: (val) => val.toFixed(0)
      }
    },
    yaxis: {
      tooltip: { enabled: true },
      labels: { style: { colors: '#94a3b8' } }
    },
    grid: { borderColor: 'rgba(255,255,255,0.1)' },
    plotOptions: {
      candlestick: {
        colors: {
          upward: '#4ade80',
          downward: '#f87171'
        }
      }
    },
    annotations: {
      y: [
        ...resistance.map(r => ({
          y: r.level,
          borderColor: '#f87171',
          strokeDashArray: 4,
          label: {
            borderColor: '#f87171',
            style: { color: '#fff', background: '#f87171' },
            text: 'Resistance'
          }
        })),
        ...support.map(s => ({
          y: s.level,
          borderColor: '#4ade80',
          strokeDashArray: 4,
          label: {
            borderColor: '#4ade80',
            style: { color: '#fff', background: '#4ade80' },
            text: 'Support'
          }
        }))
      ],
      points: sweeps.map(s => ({
        x: s.index,
        y: s.price,
        marker: {
          size: 6,
          fillColor: s.type === 'sell' ? '#f87171' : '#4ade80',
          strokeColor: '#fff',
          radius: 2
        },
        label: {
          borderColor: 'transparent',
          style: {
            color: '#fff',
            background: s.type === 'sell' ? '#f87171' : '#4ade80'
          },
          text: `Sweep (${s.type})`
        }
      }))
    }
  };

  const chartSeries = [{ data: ohlc }];

  const equityData = equity.map((e, i) => ({ index: i, equity: e }));

  return (
    <div style={{ padding: '32px', maxWidth: '1400px', margin: '0 auto', width: '100%', boxSizing: 'border-box' }}>
      <header style={{ marginBottom: '32px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <h1 className="text-gradient">Liquidity Sweep Reversal</h1>
          <p style={{ color: '#94a3b8', margin: '8px 0 0' }}>Quantitative Trading Dashboard</p>
        </div>
        <button 
          onClick={fetchData}
          className="glass" 
          style={{ padding: '8px 16px', display: 'flex', alignItems: 'center', gap: '8px', cursor: 'pointer', border: '1px solid rgba(255,255,255,0.2)', color: 'white', fontWeight: 600, background: 'transparent' }}
        >
          <RefreshCw size={16} /> Refresh
        </button>
      </header>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '24px', marginBottom: '32px' }}>
        <div className="glass kpi-card">
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
            <Activity color="#3b82f6" />
            <span className="kpi-title">Win Rate</span>
          </div>
          <span className="kpi-value">{(performance.win_rate * 100).toFixed(1)}%</span>
        </div>
        <div className="glass kpi-card">
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
            <TrendingUp color="#4ade80" />
            <span className="kpi-title">Total Returns</span>
          </div>
          <span className="kpi-value">{(performance.returns).toFixed(2)}%</span>
        </div>
        <div className="glass kpi-card">
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
            <AlertTriangle color="#f87171" />
            <span className="kpi-title">Max Drawdown</span>
          </div>
          <span className="kpi-value">{(performance.drawdown * 100).toFixed(2)}%</span>
        </div>
      </div>

      <div className="glass" style={{ padding: '24px', marginBottom: '32px' }}>
        <h2 style={{ marginBottom: '16px', fontSize: '20px' }}>Market Structure & Sweeps</h2>
        <div style={{ height: '500px' }}>
          <Chart options={chartOptions} series={chartSeries} type="candlestick" height="100%" />
        </div>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '24px', marginBottom: '32px' }}>
        <div className="glass" style={{ padding: '24px' }}>
          <h2 style={{ marginBottom: '16px', fontSize: '20px' }}>Equity Curve</h2>
          <div style={{ height: '300px' }}>
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={equityData}>
                <defs>
                  <linearGradient id="colorEq" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#3b82f6" stopOpacity={0.3}/>
                    <stop offset="95%" stopColor="#3b82f6" stopOpacity={0}/>
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
                <XAxis dataKey="index" stroke="#94a3b8" />
                <YAxis stroke="#94a3b8" domain={['auto', 'auto']} />
                <RechartsTooltip 
                  contentStyle={{ backgroundColor: '#1e293b', border: 'none', borderRadius: '8px' }}
                  itemStyle={{ color: '#fff' }}
                />
                <Area type="monotone" dataKey="equity" stroke="#3b82f6" fillOpacity={1} fill="url(#colorEq)" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="glass" style={{ padding: '24px', overflowY: 'auto', maxHeight: '400px' }}>
          <h2 style={{ marginBottom: '16px', fontSize: '20px' }}>Trade History</h2>
          <table className="data-table">
            <thead>
              <tr>
                <th>Type</th>
                <th>Entry</th>
                <th>Target</th>
                <th>PnL</th>
              </tr>
            </thead>
            <tbody>
              {trades.map((t, idx) => (
                <tr key={idx}>
                  <td><span className={`badge ${t.type}`}>{t.type}</span></td>
                  <td>{t.entry.toFixed(5)}</td>
                  <td>{t.target.toFixed(5)}</td>
                  <td>
                    <span className={`badge ${t.pnl > 0 ? 'positive' : 'negative'}`}>
                      {t.pnl > 0 ? '+' : ''}{t.pnl.toFixed(2)} R
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

export default App;
