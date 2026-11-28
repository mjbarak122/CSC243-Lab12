def points_by_team(scores, teams):
    totals = {}
    for team, players in teams.items():
        totals[team] = sum(scores[player] for player in players)
    return totals


def main():
    scores = {}
    teams = {}

    with open("players.txt") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            name, points, team = line.split()
            scores[name] = int(points)
            if team not in teams:
                teams[team] = []
            teams[team].append(name)

    print("Scores:", scores)
    print("Teams:", teams)
    print("Points by team:", points_by_team(scores, teams))


if __name__ == "__main__":
    main()
