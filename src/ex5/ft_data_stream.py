import random
from typing import Generator  # noqa: UP035 - typing.Generator is authorized

PLAYERS = ("alice", "bob", "charlie", "dylan")
ACTIONS = (
    "run",
    "eat",
    "sleep",
    "grab",
    "move",
    "climb",
    "swim",
    "release",
    "use",
)

Event = tuple[str, str]


def gen_event() -> Generator[Event, None, None]:
    while True:
        name = random.choice(PLAYERS)
        action = random.choice(ACTIONS)
        yield (name, action)


def consume_event(event_list: list[Event]) -> Generator[Event, None, None]:
    while event_list:
        index = random.randrange(len(event_list))
        yield event_list.pop(index)


def main() -> None:
    print("=== Game Data Stream Processor ===")
    events = gen_event()
    for i in range(1000):
        name, action = next(events)
        print(f"Event {i}: Player {name} did action {action}")

    event_list: list[Event] = []
    for _ in range(10):
        # PERF401: list comprehensions are introduced in ex6
        event_list.append(next(events))  # noqa: PERF401
    print(f"Built list of 10 events: {event_list}")

    for event in consume_event(event_list):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {event_list}")


if __name__ == "__main__":
    main()
