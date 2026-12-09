import random

ACHIEVEMENTS: tuple[str, ...] = (
    "First Steps",
    "Speed Runner",
    "Survivor",
    "Strategist",
    "Sharp Mind",
    "Boss Slayer",
    "Untouchable",
    "Unstoppable",
    "Treasure Hunter",
    "Master Explorer",
    "Hidden Path Finder",
    "Collector Supreme",
    "Crafting Genius",
    "World Savior",
)

PLAYERS: tuple[str, ...] = ("Alice", "Bob", "Charlie", "Dylan")
Player = tuple[str, set[str]]

MIN_PICK = 5
MAX_PICK = 9


def gen_player_achievements() -> set[str]:
    pick_len = random.randint(MIN_PICK, MAX_PICK)
    return set(random.sample(ACHIEVEMENTS, pick_len))


def main() -> None:
    print("=== Achievement Tracker System ===")

    players: list[Player] = []

    for name in PLAYERS:
        # PERF401: list comprehensions are introduced in ex6
        players.append((name, gen_player_achievements()))  # noqa: PERF401

    print(f"{players=}")  # ! for test


if __name__ == "__main__":
    main()
