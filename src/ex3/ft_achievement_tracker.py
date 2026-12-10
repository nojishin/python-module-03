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

MIN_PICK = len(ACHIEVEMENTS) // 3
MAX_PICK = len(ACHIEVEMENTS) * 2 // 3


def gen_player_achievements() -> set[str]:
    pick_len = random.randint(MIN_PICK, MAX_PICK)
    return set(random.sample(ACHIEVEMENTS, pick_len))


def union_all(players: list[Player]) -> set[str]:
    result: set[str] = set()
    for _, achievements in players:
        result = result.union(achievements)
    return result


def intersect_all(players: list[Player]) -> set[str]:
    if not players:
        return set()
    _, result = players[0]
    for _, achievements in players[1:]:
        result = result.intersection(achievements)
    return result


def others_union(players: list[Player], name: str) -> set[str]:
    result: set[str] = set()
    for other_name, achievements in players:
        if other_name == name:
            continue
        result = result.union(achievements)
    return result


def main() -> None:
    print("=== Achievement Tracker System ===")

    players: list[Player] = []
    for name in PLAYERS:
        # PERF401: list comprehensions are introduced in ex6
        players.append((name, gen_player_achievements()))  # noqa: PERF401

    for name, achievements in players:
        print(f"Player {name}: {achievements}")
    print()

    print(f"All distinct achievements: {union_all(players)}")
    print()

    print(f"Common achievements: {intersect_all(players)}")
    print()

    for name, achievements in players:
        unique = achievements.difference(others_union(players, name))
        print(f"Only {name} has: {unique}")
    print()

    all_achievements = set(ACHIEVEMENTS)
    for name, achievements in players:
        missing = all_achievements.difference(achievements)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    main()
