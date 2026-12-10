import sys


def parse_item(arg: str) -> tuple[str, int]:
    name, sep, quantity = arg.partition(":")
    if not sep:
        msg = f"Error - invalid parameter '{arg}'"
        raise ValueError(msg)
    name = name.strip()
    if not name:
        msg = f"Error - empty item name '{arg}'"
        raise ValueError(msg)
    try:
        return name, int(quantity)
    except ValueError as e:
        msg = f"Quantity error for '{name}': {e}"
        raise ValueError(msg) from e


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in args:
        try:
            name, quantity = parse_item(arg)
        except ValueError as e:
            print(e)
            continue
        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue
        inventory[name] = quantity
    return inventory


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = parse_inventory(sys.argv[1:])
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    print(
        f"Total quantity of the {len(inventory)} "
        f"items: {sum(inventory.values())}",
    )


if __name__ == "__main__":
    main()
