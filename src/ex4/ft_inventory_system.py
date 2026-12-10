import sys


def parse_item(arg: str) -> tuple[str, int]:
    name, sep, raw_quantity = arg.partition(":")
    if not sep:
        msg = f"Error - invalid parameter '{arg}'"
        raise ValueError(msg)
    name = name.strip()
    if not name:
        msg = f"Error - empty item name '{arg}'"
        raise ValueError(msg)
    try:
        quantity = int(raw_quantity)
    except ValueError as e:
        msg = f"Quantity error for '{name}': {e}"
        raise ValueError(msg) from e
    if quantity < 1:
        msg = f"Quantity error for '{name}': must be at least 1"
        raise ValueError(msg)
    return name, quantity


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


def most_abundant(inventory: dict[str, int]) -> str:
    names = list(inventory.keys())
    most = names[0]
    for name in names[1:]:
        if inventory[name] > inventory[most]:
            most = name
    return most


def least_abundant(inventory: dict[str, int]) -> str:
    names = list(inventory.keys())
    least = names[0]
    for name in names[1:]:
        if inventory[name] < inventory[least]:
            least = name
    return least


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory(sys.argv[1:])
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    total = sum(inventory.values())
    print(
        f"Total quantity of the {len(inventory)} items: {total}",
    )

    for name in inventory:
        percent = round(inventory[name] / total * 100, 1)
        print(f"Item {name} represents {percent}%")

    if inventory:
        most = most_abundant(inventory)
        least = least_abundant(inventory)
        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity {inventory[least]}")
    else:
        print("Inventory is empty - no most or least abundant item")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
