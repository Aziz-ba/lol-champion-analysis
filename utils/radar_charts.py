import matplotlib.pyplot as plt
import numpy as np

def plot_champion_radar(champion_name, stats):
    """
    Generates a radar chart for a champion based on 6 stat dimensions.
    stats: dict containing 'attack', 'defense', 'magic', 'difficulty', 'mobility', 'utility'
    """
    categories = ['Attack', 'Defense', 'Magic', 'Difficulty', 'Mobility', 'Utility']
    values = [stats.get(cat.lower(), 0) for cat in categories]
    
    # Calculate angles for each category
    angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False).tolist()

    # Close the loop by repeating the first value and angle
    values += values[:1]
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
    ax.fill(angles, values, color='skyblue', alpha=0.4)
    ax.plot(angles, values, color='blue', linewidth=2)

    # Fix axis labels
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories)
    ax.set_title(f"Champion Stats: {champion_name}", size=15, pad=20)
    
    return fig