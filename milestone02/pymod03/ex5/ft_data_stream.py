import typing
import random

ACTIONS: list[str] = ["run", "eat", "sleep", "grab",
                      "move", "climb", "swim", "release"]

PLAYERS: list[str] = ["alice", "bob", "charlie", "dylan"]

pair = tuple[str, str]


def gen_event() -> typing.Generator[pair, None, None]:
    while True:
        rand_player = random.choice(PLAYERS)
        rand_action = random.choice(ACTIONS)
        yield (rand_player, rand_action)


def consume_event(ev_list: list[pair]) -> typing.Generator[pair, None, None]:
    while len(ev_list) > 0:
        rand_int = random.randint(0, len(ev_list) - 1)
        yield ev_list.pop(rand_int)


def main() -> None:
    print("=== Game Data Stream Processor ===")
    generate = gen_event()
    for n in range(1000):
        player, action = next(generate)
        print(f"Event {n}: Player {player} did action {action}")

    list_events: list[pair] = []
    for _ in range(10):
        player, action = next(generate)
        list_events.append((player, action))
    print(f"Built list of 10 events: {list_events}")

    for pop_event in consume_event(list_events):
        print(f"Got event from list: {pop_event}")
        print(f"Remains in list: [{list_events}]")



if __name__ == "__main__":
    main()
