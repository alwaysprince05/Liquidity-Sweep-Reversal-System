import matplotlib.pyplot as plt

from mpl_toolkits.mplot3d import Axes3D
import numpy as np

def plot_trades(df, resistance_levels, support_levels, sweeps, trades, equity):
    fig = plt.figure(figsize=(16, 10))
    gs = fig.add_gridspec(2, 1, height_ratios=[3, 1])
    ax = fig.add_subplot(gs[0, 0], projection='3d')
    x = np.arange(len(df))
    y = df['Close'].values
    z = np.zeros_like(x)
    # 3D price line
    ax.plot(x, y, z, label='Close', color='black', lw=2)
    # Liquidity zones as 3D horizontal lines
    for idx, level in resistance_levels:
        ax.plot([0, len(df)], [level, level], [0, 0], color='red', linestyle='--', alpha=0.5)
    for idx, level in support_levels:
        ax.plot([0, len(df)], [level, level], [0, 0], color='green', linestyle='--', alpha=0.5)
    # Sweep points
    for s in sweeps:
        color = 'red' if s['type']=='sell' else 'green'
        ax.scatter(s['index'], s['price'], 0, color=color, marker='o', s=80, edgecolor='k', zorder=5, label=f"Sweep {s['type']}")
    # Trade entries
    for t in trades:
        color = 'red' if t['type']=='sell' else 'green'
        ax.scatter(t['entry_idx'], t['entry'], 0.1, color=color, marker='^', s=100, zorder=6, label=f"Entry {t['type']}")
    ax.set_title('Liquidity Sweep Reversal System (3D)')
    ax.set_xlabel('Index')
    ax.set_ylabel('Price')
    ax.set_zlabel('Z')
    # Remove duplicate legend entries
    handles, labels = ax.get_legend_handles_labels()
    by_label = dict(zip(labels, handles))
    ax.legend(by_label.values(), by_label.keys())
    # 2D Equity curve below
    ax2 = fig.add_subplot(gs[1, 0])
    ax2.plot(equity, color='blue')
    ax2.set_title('Equity Curve')
    plt.tight_layout()
    plt.show()
