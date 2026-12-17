# 🎮 League of Legends - Champion & Meta Analysis

An exploratory data-analysis project on **League of Legends** champions: collecting, cleaning and analyzing champion stats to answer a real gameplay question - **what makes a strong team composition?**

Built from a Kaggle Solo/Duo-Queue dataset, with heavy use of **pandas** and interactive **plotly / seaborn** visualizations.

---

## ❓ The question

> Based on high-level play (Worlds - the best teams and stats in the world), **which team composition tends to win**, and how do champions perform across roles?

---

## 🧭 What the analysis does

- **Classifies every champion** by its 6 archetypes - *Assassin, Fighter, Mage, Marksman, Support, Tank*.
- Breaks champions down by their 5 **roles / lanes** - Top, Mid, ADC, Support, Jungle - using **role-rate %** (how often a champion is played in each lane).
- Computes a **tier score** = relationship between **pick rate** and **win rate**, to rank champion strength in the current meta.
- Visualizes distributions and win/pick relationships to reason about **composition balance**.

---

## 🏆 Key Findings

Per-lane conclusions drawn from the pick-rate / win-rate / ban-rate analysis (notebook cells under *"Conclusion d'analyse"*):

| Lane | Dominant archetype | Why |
|---|---|---|
| **Top** | Fighters / bruisers | Best pick-rate-to-win-rate ratio in the current patch (e.g. Aatrox: heavily played *and* winning, hence a "God" tier score). |
| **Mid** | Mages | Consistently ahead on the win-rate curve across the most-played champions. |
| **ADC** | Marksmen only | The role has a single archetype, so the "best" pick is purely patch/item dependent rather than archetype dependent. |
| **Support** | Enchanters | Outperform damage-support mages (Brand, Vel'Koz, Heimerdinger) - enchanters are picked and win more. |
| **Jungle** | Mixed, patch-dependent | Top 5 junglers split 3 Fighters / 1 Marksman / 1 Assassin; standout picks: **Graves** (Marksman), **Viego** (Assassin), **Lee Sin** (Fighter). |

**Ban-rate signal (what the enemy team fears most):**
- **Top:** bruisers are banned most - the same archetype that dominates the lane.
- **Mid:** assassins are banned more than mages, despite mages winning more - a strong early-game assassin can end the lane before the mage scales.
- **Support:** enchanters are banned most - champions like Lulu, Renata or Yuumi can make an ADC "broken" and swing a game by themselves.
- **Jungle:** fighters are the most feared - enough damage *and* tankiness to take over the late game (e.g. Lee Sin, Hecarim).

**Resulting composition** (archetype-driven, no champion-synergy modeling):

| Role | Champion(s) | Archetype |
|---|---|---|
| Top | Aatrox | Fighter |
| Mid | Sylas / Akali / Syndra | Mage |
| ADC | Kai'Sa / Caitlyn / Ezreal | Marksman |
| Support | Nami / Yuumi / Lux | Enchanter |
| Jungle | Viego / Graves / Lee Sin | Assassin / Fighter / Marksman |

> The analysis flags that assassin supports actually test with better stats than enchanters, but the recommended comp sticks with enchanters since that is what the archetype-level data in the *Support* lane consistently favors.

---

## 📅 Data Freshness
**Patch Version:** Reflected by the Kaggle Solo/Duo Queue dataset.
**Update Process:** Update the source data and rerun the cells in `notebooks/lol_champion_analysis.ipynb` to regenerate the analysis.

## 📊 Data

- **Source:** Kaggle - League of Legends Solo/Duo Queue statistics (champion pick rate, win rate, role rate, etc.).
- The notebook covers the full flow: **collection → cleaning → classification → analysis → visualization**.

---

## 📥 Get the data

The dataset is **not included** in this repo (too large for Git).

1. Download **"League of Legends Champion Stats 12.21"** from Kaggle:  
   https://www.kaggle.com/datasets/vivovinco/league-of-legends-champion-stats
2. Place the CSV file in the `data/` folder with a `;` separator, so the path is:  
   `data/League of Legends Champion Stats 12.21.csv`

---

## 🚀 Run it

```bash
pip install -r requirements.txt
jupyter notebook notebooks/lol_champion_analysis.ipynb
```

> Outputs were cleared to keep the notebook lightweight - run the cells to regenerate the (interactive) charts.

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white)
![seaborn](https://img.shields.io/badge/seaborn-4C72B0?style=flat-square)

Python · pandas · numpy · plotly · seaborn · matplotlib

---

## 📚 What this project demonstrates

- Turning a raw gaming dataset into a **structured analytical study**
- **Feature engineering** (archetypes, role-rate, tier score from pick/win rates)
- **Exploratory data analysis** and interactive visualization
- Framing and investigating a concrete, domain-driven question

---

## 📄 License

Released under the [MIT License](LICENSE).
