import sys


def parse_scores(args: list[str]) -> list[int]:
    scores: list[int] = []
    for arg in args:
        try:
            scores.append(int(arg))
        except ValueError:  # noqa: PERF203 - skip invalid args one by one
            print(f"Invalid parameter: '{arg}'")
    return scores


def print_stats(scores: list[int]) -> None:
    players = len(scores)
    print(f"Total players: {players}")
    total = sum(scores)
    print(f"Total score: {total}")

    try:
        average = total / players
        print(f"Average score: {average}")
    except OverflowError:
        print("Average score: too large to compute")

    high = max(scores)
    print(f"High score: {high}")
    low = min(scores)
    print(f"Low score: {low}")
    score_range = high - low
    print(f"Score range: {score_range}")


def main() -> None:
    print("=== Player Score Analytics ===")

    scores = parse_scores(sys.argv[1:])

    if not scores:
        print(
            "No scores provided. "
            "Usage: python3 ft_score_analytics.py <score1> <score2> ...",
        )
        return

    print(f"Scores processed: {scores}")
    print_stats(scores)


if __name__ == "__main__":
    main()
