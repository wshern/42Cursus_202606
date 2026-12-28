import sys


def find_minmax(invtry: dict[str, int], type: str) -> str:
    current: str = list(invtry.keys())[0]
    if type == "max":
        for item in invtry:
            if invtry[item] > invtry[current]:
                current = item
    elif type == "min":
        for item in invtry:
            if invtry[item] < invtry[current]:
                current = item
    return current


def main() -> None:
    inventory: dict[str, int] = {}

    print("=== Inventory System Analysis ===")
    for text in sys.argv[1:]:
        try:
            str_key, str_value = text.split(":")
        except ValueError:
            print(f"Error - invalid parameter {text!r}")
            continue

        try:
            int_value = int(str_value)
        except ValueError as e:
            print(f"Quantity error for {str_key!r}: {e}")
            continue
        if int_value < 1:
            print(f"Quantity error for {str_key!r}: min quantity is 1")
            continue

        if str_key in inventory:
            print(f"Redundant item {str_key!r} - discarding")
        else:
            inventory[str_key] = int_value

    print(f"Got inventory: {inventory}")
    if len(inventory) == 0:
        print("Inventory is empty")
        return

    itemlist: list[str] = list(inventory.keys())
    itemtype: int = len(inventory.keys())
    totalqty: int = sum(inventory.values())
    print(f"Item list: {itemlist}")
    print(f"Total quantity of the {itemtype}"
          f" items: {totalqty}")
    for item in inventory:
        qty: int = inventory[item]
        perc: float = round(qty * 100 / totalqty, 1)
        print(f"Item {item} represents {perc}%")
    
    maxqty = find_minmax(inventory, "max")
    print(f"Item most abundant: {maxqty} with "
          f"quantity {inventory[maxqty]}")
    
    minqty = find_minmax(inventory, "min")
    print(f"Item least abundant: {minqty} with "
          f"quantity {inventory[minqty]}")
    
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()