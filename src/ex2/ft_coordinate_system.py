import math


def to_float(param: str) -> float:
    try:
        return float(param)
    except ValueError as e:
        msg = f"Error on parameter '{param}': {e}"
        raise ValueError(msg) from e


def parse_coords(text: str) -> tuple[float, float, float]:
    try:
        x, y, z = text.split(",")
    except ValueError as e:
        msg = "Invalid syntax"
        raise ValueError(msg) from e
    return (to_float(x), to_float(y), to_float(z))


def get_player_pos() -> tuple[float, float, float]:
    while True:
        text = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            return parse_coords(text)
        except ValueError as e:
            print(e)


def distance(
    a: tuple[float, float, float],
    b: tuple[float, float, float],
) -> float:
    ax, ay, az = a
    bx, by, bz = b

    return math.sqrt((bx - ax) ** 2 + (by - ay) ** 2 + (bz - az) ** 2)


def main() -> None:
    print("=== Game Coordinate System ===")
    print()

    print("Get a first set of coordinates")
    first_pos = get_player_pos()
    print(f"Got a first tuple: {first_pos}")
    print(f"It includes: X={first_pos[0]}, Y={first_pos[1]}, Z={first_pos[2]}")
    print(f"Distance to center: {distance(first_pos, (0, 0, 0)):.4f}")
    print()

    print("Get a second set of coordinates")
    second_pos = get_player_pos()
    print(
        "Distance between the 2 sets of coordinates: "
        f"{distance(first_pos, second_pos):.4f}",
    )


if __name__ == "__main__":
    main()
