import random


ACHIEVEMENTS: list[str] = ['Crafting Genius', 'Strategist', 'World Savior',
                           'Speed Runner', 'Survivor', 'Master Explorer',
                           'Treasure Hunter', 'Unstoppable', 'First Steps',
                           'Collector Supreme', 'Untouchable', 'Sharp Mind',
                           'Boss Slayer']


def gen_player_achievements() -> set[str]:
    random_int = random.randint(4, 9)
    random_list = random.sample(ACHIEVEMENTS, random_int)
    return set(random_list)


def main() -> None:
    players: list[tuple[str, set[str]]] = [
        ("Alice", gen_player_achievements()),
        ("Bob", gen_player_achievements()),
        ("Charlie", gen_player_achievements()),
        ("Dylan", gen_player_achievements())
    ]
    for name, items in players:
        print(f"Player {name}: {items}")

    distinct_achv: set[str] = set()
    common_achv: set[str] = set(ACHIEVEMENTS)
    for name, items in players:
        distinct_achv = distinct_achv.union(items)
        common_achv = common_achv.intersection(items)
    print(f"\nAll distinct achievements: {distinct_achv}\n")
    print(f"Common achievements: {common_achv}\n")

    for name, items in players:
        exception: set[str] = set()
        for ex_name, ex_items in players:
            if ex_name != name:
                exception = exception.union(ex_items)
        print(f"Only {name} has: {items.difference(exception)}")

    print()
    allitems: set[str] = set(ACHIEVEMENTS)
    for name, items in players:
        print(f"{name} is missing: {allitems.difference(items)}")


if __name__ == "__main__":
    main()


# def main() -> None:
#     alice = gen_player_achievements()
#     bob = gen_player_achievements()
#     charlie = gen_player_achievements()
#     dylan = gen_player_achievements()

#     print("=== Achievement Tracker System ===\n")
#     print(f"Player Alice: {alice}\n"
#           f"Player Bob: {bob}\n"
#           f"Player Charlie: {charlie}\n"
#           f"Player Dylan: {dylan}\n")

#     distinct_achv = set.union(alice, bob, charlie, dylan)
#     common_achv = set.intersection(alice, bob, charlie, dylan)
#     print(f"All distinct achievements: {distinct_achv}\n")
#     print(f"Common achievements: {common_achv}")
#     print(f"Only Alice has: {alice.difference(bob, charlie, dylan)}\n"
#           f"Only Bob has: {bob.difference(alice, charlie, dylan)}\n"
#           f"Only Charlie has: {charlie.difference(bob, alice, dylan)}\n"
#           f"Only Dylan has: {dylan.difference(bob, charlie, alice)}\n")

#     achv = set(ACHIEVEMENTS)
#     print(f"Alice is missing: {achv.difference(alice)}\n"
#           f"Bob is missing: {achv.difference(bob)}\n"
#           f"Charlie is missing: {achv.difference(charlie)}\n"
#           f"Dylan is missing: {achv.difference(dylan)}\n")
