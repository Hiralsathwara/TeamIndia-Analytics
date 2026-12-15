<<<<<<< HEAD
# 🏏 TeamIndia Analytics 

[Test to Click here](https://teamindia-analytics.streamlit.app/)

An interactive cricket analytics dashboard for exploring Indian cricket player statistics, comparing individual performances, and discovering insights through data visualization.

Built with Python, Streamlit, Pandas and Plotly, this project demonstrates exploratory data analysis, interactive dashboard development and statistical comparison.

## Features

### 📋 Overview
- Dynamic KPI cards for total players, player appearances, runs and wickets.
- Filter players by role and minimum matches played.
- Interactive player statistics table.
- Top 3 run scorers and wicket takers.

### 📊 Visual Insights
- Bubble scatter chart for runs versus matches played.
- Donut chart for wicket distribution.
- Bar chart comparing player experience.
- Interactive charts with hover details.

### 🔍 Player Analysis
- Side-by-side comparison of two players.
- Individual performance metrics and statistical comparison table.
- Separate charts for matches, runs and wickets.
- Player search with profile statistics and a photo where available.

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python | Application logic |
| Streamlit | Interactive dashboard |
| Pandas | Data manipulation and analysis |
| Plotly Express | Interactive data visualization |
| Streamlit Option Menu | Sidebar navigation |

## Dataset

The application contains an embedded sample dataset of nine Indian cricket players. No external CSV file is required.

| Field | Description |
| --- | --- |
| Name | Player name |
| Role | Batsman, Bowler or All-Rounder |
| Matches | Sample number of matches played |
| Runs | Sample total runs |
| Wickets | Sample total wickets |
| Image | Optional player photo URL |

**Note:** The statistics are illustrative sample data, not verified official or live cricket records. Total player appearances are the sum of individual match counts, not the number of unique team matches. The optional external photo may require internet access.

## Project Structure

```text
TeamIndia-Analytics/
├── app.py
├── requirements.txt
└── README.md
```

## Installation and Usage

1. Clone the repository (assuming the recommended repository name is used):

   ```bash
   git clone https://github.com/Hiralsathwara/TeamIndia-Analytics.git
   cd TeamIndia-Analytics
   ```

2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit application:

   ```bash
   streamlit run app.py
   ```

4. Open the local URL displayed in the terminal, typically `http://localhost:8501`.

## Skills Demonstrated

- Exploratory data analysis (EDA)
- Data filtering, aggregation and ranking
- KPI development and reporting
- DataFrame reshaping using Pandas `melt()`
- Interactive visualization and dashboard development
- Comparative performance analysis

## Future Enhancements

- Integrate verified cricket statistics or a live cricket API.
- Add format-wise analysis for ODI, Test and T20 matches.
- Include historical performance trends and additional batting and bowling metrics.
- Add downloadable analytics reports.
- Deploy the dashboard on Streamlit Community Cloud.

## Author

**Hiral Sathwara**

GitHub: [Hiralsathwara](https://github.com/Hiralsathwara)

---

If you find this project useful, consider giving the repository a star! ⭐
