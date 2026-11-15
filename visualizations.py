import matplotlib.pyplot as plt
import numpy as np

RADAR_LABELS = ['attack', 'defense', 'magic', 'difficulty', 'mobility', 'utility']

def plot_champion_radar(champion_name, stats, max_val=10, color='teal'):
    """
    Generates a radar chart for a champion based on 6 stat dimensions.
    stats: dict containing 'attack', 'defense', 'magic', 'difficulty', 'mobility', 'utility'
    """
    labels = RADAR_LABELS
    values = [stats.get(label, 0) for label in labels]
    
    num_vars = len(labels)
    angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
    
    # Close the polygon by repeating the first value and angle
    values += values[:1]
    angles += angles[:1]
    
    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    
    ax.fill(angles, values, color=color, alpha=0.3)
    ax.plot(angles, values, color=color, linewidth=2)
    
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels)
    ax.set_ylim(0, max_val)
    
    plt.title(f"Stats Analysis: {champion_name}", size=14, pad=20)
    
    return fig

def plot_champion_comparison_radar(champions_stats, max_val=10):
    """
    Generates an overlapping radar chart comparing multiple champions across 6 stat dimensions.
    champions_stats: dict mapping champion_name to stats dict
    """
    labels = RADAR_LABELS
    num_vars = len(labels)
    angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
    angles += angles[:1]
    
    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
    
    for idx, (champion_name, stats) in enumerate(champions_stats.items()):
        values = [stats.get(label, 0) for label in labels]
        values += values[:1]
        c = colors[idx % len(colors)]
        ax.plot(angles, values, color=c, linewidth=2, label=champion_name)
        ax.fill(angles, values, color=c, alpha=0.15)
        
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels)
    ax.set_ylim(0, max_val)
    ax.legend(loc='upper right', bbox_to_anchor=(1.2, 1.1))
    plt.title("Champion Stats Comparison", size=14, pad=20)
    
    return fig