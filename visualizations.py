import matplotlib.pyplot as plt
import numpy as np

def plot_champion_radar(champion_name, stats):
    """
    Generates a radar chart for a champion based on 6 stat dimensions.
    stats: dict containing 'attack', 'defense', 'magic', 'difficulty', 'mobility', 'utility'
    """
    labels = ['attack', 'defense', 'magic', 'difficulty', 'mobility', 'utility']
    values = [stats.get(label, 0) for label in labels]
    
    num_vars = len(labels)
    angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
    
    # Close the polygon by repeating the first value and angle
    values += values[:1]
    angles += angles[:1]
    
    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
    ax.fill(angles, values, color='teal', alpha=0.3)
    ax.plot(angles, values, color='teal', linewidth=2)
    
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels)
    plt.title(f"Stats Analysis: {champion_name}", size=14, pad=20)
    
    return fig