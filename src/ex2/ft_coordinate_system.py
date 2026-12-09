import math

Coords = tuple[float, float, float]
CENTER: Coords = (0.0, 0.0, 0.0)


def to_float(param: str) -> float:
    try:
        return float(param)
    except ValueError as e:
        msg = f"Error on parameter '{param}': {e}"
        raise ValueError(msg) from e


def parse_coords(text: str) -> Coords:
    try:
        x, y, z = text.split(",")
    except ValueError as e:
        msg = "Invalid syntax"
        raise ValueError(msg) from e
    return (to_float(x), to_float(y), to_float(z))


def get_player_pos() -> Coords:
    while True:
        text = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            return parse_coords(text)
        except ValueError as e:
            print(e)


def distance(p1: Coords, p2: Coords) -> float:
    x1, y1, z1 = p1
    x2, y2, z2 = p2

    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)


def print_distance(label: str, p1: Coords, p2: Coords) -> None:
    try:
        dist = distance(p1, p2)
    except OverflowError:
        print(f"{label}: too large to compute")
        return
    print(f"{label}: {round(dist, 4)}")


def main() -> None:
    print("=== Game Coordinate System ===")
    print()

    print("Get a first set of coordinates")
    first_pos = get_player_pos()
    print(f"Got a first tuple: {first_pos}")
    x1, y1, z1 = first_pos
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    print_distance("Distance to center", first_pos, CENTER)
    print()

    print("Get a second set of coordinates")
    second_pos = get_player_pos()
    print_distance(
        "Distance between the 2 sets of coordinates",
        first_pos,
        second_pos,
    )


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
        print("Input cancelled.")
