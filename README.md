# ⚽ São Paulo FC — 2025 Brasileirão Season Analysis

Exploratory analysis and interactive **Streamlit** dashboard of São Paulo FC's 38 matches in the 2025 Brazilian Série A (*Brasileirão*). The project covers the full workflow: cleaning raw match data, building derived metrics, exploring them in a notebook and presenting them in a dashboard.

🔗 **Live app:** https://spfc-estatisticas.streamlit.app/

> The app is hosted on Streamlit Community Cloud and goes to sleep after a period without visits. If it is asleep, click **"Yes, get this app back up!"** and wait a few seconds.

![SPFC 2025 dashboard](images/dashboard.png)

---

## 🎯 Questions

- How did the team perform overall (wins, draws, losses, points and points percentage)?
- Which opponents did São Paulo beat most often, and which ones caused the most trouble?
- How different was the team at home and away, in attack and in defense?
- How did the points total evolve over the season?

## 📌 Key Findings

| Metric | Value |
|---|---|
| Matches | 38 |
| Record (W-D-L) | 14 – 9 – 15 |
| Points | 51 (44.7% of the points available) |
| Goals for / against | 43 / 47 (goal difference: −4) |

- **Strong at home, weak away.** At home the team won 10 of 19 matches and took 59.6% of the points available, with 27 goals scored and 17 conceded. Away it won only 4 of 19 matches (29.8% of the points), scoring 16 and conceding 30.
- **Defense was the bigger problem away from home:** the team conceded almost twice as many goals away as at home.
- **Coaching change:** under Luis Zubeldía the team took 9 points in 11 matches (27.3%). Under Hernán Crespo it took 42 points in 27 matches (51.9%).

## 🧹 Data Preparation (`limpagem.py`)

Starting from the raw match file (`dados-spfc.csv`), the script:

- drops empty columns, standardizes column names and parses the match dates;
- removes league-table positions from the team names;
- splits the score into home and away goals;
- flags whether São Paulo played at home or away;
- derives the result (W/D/L), points, goals scored, goals conceded and goal difference from São Paulo's perspective.

The output is `dados-spfc-limpo.csv`, used by both the notebook and the dashboard.

## 🖥️ Dashboard (`app.py`)

- KPI cards: matches, wins, losses, draws, goal difference and points percentage.
- **Top opponents beaten** and **toughest opponents** (by share of wins and losses against each team).
- **Points progression** across the season.
- **Consistency: attack vs defense**, and **home vs away** comparisons of goals scored and conceded.

> The dashboard labels are in Portuguese, since it was built for Brazilian football fans.

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat&logo=plotly&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)

Python · Pandas · NumPy · Matplotlib · Plotly · Streamlit

## 📁 Project Structure

```
Analise-do-SPFC-2025/
├── dados-spfc.csv          # Raw match data
├── limpagem.py             # Data cleaning and feature creation
├── dados-spfc-limpo.csv    # Cleaned dataset
├── analise.ipynb           # Exploratory analysis notebook
├── app.py                  # Streamlit dashboard
├── style.css               # Dashboard styling
├── images/dashboard.png    # Dashboard screenshot
├── requirements.txt
└── README.md
```

## ▶️ How to Run

```bash
git clone https://github.com/beatrizgba/Analise-do-SPFC-2025.git
cd Analise-do-SPFC-2025
pip install -r requirements.txt
streamlit run app.py
```

## 👩‍💻 Author

**Beatriz Almeida** · [LinkedIn](https://www.linkedin.com/in/beatrizgbalmeida/) · [GitHub](https://github.com/beatrizgba) · [Email](mailto:beatrizgbalmeida@gmail.com)
