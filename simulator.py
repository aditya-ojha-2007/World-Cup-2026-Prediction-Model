
import pandas as pd
import numpy as np
from collections import Counter, defaultdict
from pathlib import Path

STAGE_ORDER = ["Round of 32", "Round of 16", "Quarter-final", "Semi-final", "Final", "Champion"]

class WorldCupMonteCarlo:
    def __init__(self, teams_path, fixtures_path, bracket_path, seed=42):
        self.teams = pd.read_csv(teams_path)
        self.fixtures = pd.read_csv(fixtures_path).fillna("")
        self.bracket = pd.read_csv(bracket_path)
        self.rng = np.random.default_rng(seed)
        self.elo = dict(zip(self.teams["team"], self.teams["elo"]))

    def win_probability(self, team_a, team_b, variance=45):
        ea = self.elo.get(team_a, 1600) + self.rng.normal(0, variance)
        eb = self.elo.get(team_b, 1600) + self.rng.normal(0, variance)
        return 1 / (1 + 10 ** ((eb - ea) / 400))

    def play_match(self, team_a, team_b):
        p_a = self.win_probability(team_a, team_b)
        return team_a if self.rng.random() < p_a else team_b

    def resolve_slot(self, slot, winners):
        if isinstance(slot, str) and slot.startswith("W"):
            return winners[int(slot[1:])]
        return slot

    def simulate_once(self):
        winners = {}
        reached = defaultdict(set)

        for _, row in self.fixtures.sort_values("match_id").iterrows():
            a, b = row["team_a"], row["team_b"]
            reached["Round of 32"].update([a, b])
            winner = row["known_winner"] if row["known_winner"] else self.play_match(a, b)
            winners[int(row["match_id"])] = winner
            reached["Round of 16"].add(winner)

        for _, row in self.bracket.sort_values("match_id").iterrows():
            a = self.resolve_slot(row["slot_a"], winners)
            b = self.resolve_slot(row["slot_b"], winners)
            winner = self.play_match(a, b)
            winners[int(row["match_id"])] = winner

            rnd = row["round"]
            if rnd == "Round of 16":
                reached["Quarter-final"].add(winner)
            elif rnd == "Quarter-final":
                reached["Semi-final"].add(winner)
            elif rnd == "Semi-final":
                reached["Final"].add(winner)
            elif rnd == "Final":
                reached["Champion"].add(winner)

        return winners, reached

    def run(self, n=500):
        champion_counts = Counter()
        finalist_counts = Counter()
        stage_counts = {stage: Counter() for stage in STAGE_ORDER}
        finals = Counter()

        for _ in range(n):
            winners, reached = self.simulate_once()
            champion = winners[104]
            champion_counts[champion] += 1

            # Finalists are winners of semi-finals 101 and 102
            f1, f2 = winners[101], winners[102]
            finalist_counts[f1] += 1
            finalist_counts[f2] += 1
            finals[tuple(sorted([f1, f2]))] += 1

            for stage, teams in reached.items():
                for t in teams:
                    stage_counts[stage][t] += 1

        all_teams = self.teams["team"].tolist()
        summary = pd.DataFrame({"team": all_teams})
        summary["win_probability"] = summary["team"].map(lambda t: champion_counts[t] / n)
        summary["final_probability"] = summary["team"].map(lambda t: finalist_counts[t] / n)
        for stage in ["Round of 32","Round of 16","Quarter-final","Semi-final","Final","Champion"]:
            summary[stage] = summary["team"].map(lambda t: stage_counts[stage][t] / n)
        summary = summary.sort_values("win_probability", ascending=False).reset_index(drop=True)

        finals_df = pd.DataFrame(
            [{"final_matchup": f"{a} vs {b}", "probability": c / n} for (a,b), c in finals.items()]
        ).sort_values("probability", ascending=False).reset_index(drop=True)

        return summary, finals_df
