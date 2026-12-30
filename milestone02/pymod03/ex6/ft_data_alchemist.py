import random


PLAYERS: list[str] = ['Alice', 'bob', 'Charlie', 'dylan',
                      'Emma', 'Gregory', 'john', 'kevin', 'Liam']


def main() -> None:
    print("=== Game Data Alchemist ===")
    print(f"Initial list of players: {PLAYERS}")

    all_cap: list[str] = [name.capitalize() for name in PLAYERS]
    print(f"New list with all names capitalized: {all_cap}")

    ori_cap: list[str] = [
        cap_name for cap_name in PLAYERS if cap_name.istitle()
        ]
    print(f"New list of capitalized names only: {ori_cap}")

    results: dict[str, int] = {
        player: random.randint(100, 1000) for player in all_cap
        }
    print(f"Score dict: {results}")

    avgscore: float = sum(results.values()) / len(results.keys())
    print(f"Score average: {round(avgscore, 2)}")
    highscore: dict[str, int] = {
        name: results[name] for name in results if results[name] > avgscore
        }
    print(f"High scores: {highscore}")


if __name__ == "__main__":
    main()
