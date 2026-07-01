# FIFA World Cup 2026 Monte Carlo Simulation

A portfolio-ready Python project that simulates the FIFA World Cup 2026 knockout path using Monte Carlo methods.

## Project Overview

This system runs probabilistic tournament simulations to estimate:

- Winner probability by team
- Stage-wise advancement probability
- Most likely finalists
- Tournament bracket paths
- Upset-driven outcomes

The included snapshot starts from the Round of 32 and respects known completed results through the `known_winner` column.

## Tech Stack

- Python
- pandas / numpy
- matplotlib
- plotly
- Streamlit

## Folder Structure

```text
data/
src/
models/
dashboard/
assets/
notebooks/
```

## How the Simulation Works

1. Load qualified Round of 32 teams and Elo-style ratings.
2. Honor any completed knockout results from `data/round_of_32_fixtures.csv`.
3. Simulate all remaining matches using Elo-based win probabilities.
4. Repeat the tournament 500 times by default.
5. Aggregate champion, finalist, and stage probabilities.

## Run Locally

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run dashboard/app.py
```

## Data Refresh

To update the model:

1. Edit `data/teams.csv` if ratings or statuses change.
2. Edit `data/round_of_32_fixtures.csv` when matches finish.
3. Add the winner to `known_winner`.
4. Re-run the dashboard.

The Streamlit dashboard also supports uploading a refreshed `teams.csv`.

## Example Visuals

Images are generated in `/assets`:

- `win_probability.png`
- `stage_heatmap.png`
- `top_finalists.png`

## Important Note

This is a reproducible portfolio simulation, not betting advice. Elo values are cached project inputs and can be replaced with a licensed live football ratings feed.
