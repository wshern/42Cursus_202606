import sys


def noscore() -> None:
    print("No scores provided. "
          "Usage: python3 ft_score_analytics.py <score1> <score2> ...")


def main() -> None:
    scorelist: list[int] = []
    i: int = 1

    print("=== Player Score Analytics ===")
    # if len(sys.argv) == 1:
    #     noscore()
    #     return
    while i < len(sys.argv):
        scorestr: str = sys.argv[i]
        try:
            scoreint: int = int(scorestr)
            scorelist.append(scoreint)
        except ValueError:
            print(f"Invalid parameter: {scorestr!r}")
        i += 1
    if scorelist == []:
        noscore()
        return
    playernum: int = len(scorelist)
    totalscore: int = sum(scorelist)
    avgscore: float = totalscore / len(scorelist)
    highscore: int = max(scorelist)
    lowscore: int = min(scorelist)
    scorerange: int = highscore - lowscore
    print(f"Scores processed: {scorelist}")
    print(f"Total players: {playernum}\n"
          f"Total score: {totalscore}\n"
          f"Average score: {avgscore:.1f}\n"
          f"High score: {highscore}\n"
          f"Low score: {lowscore}\n"
          f"Score range: {scorerange}")


if __name__ == "__main__":
    main()
