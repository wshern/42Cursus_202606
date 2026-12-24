import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        init_value: str = input("Enter new coordinates as "
                                "floats in format 'x,y,z': ")
        try:
            strx, stry, strz = init_value.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        coordinates: list[float] = []
        try:
            for value in (strx, stry, strz):
                coordinates.append(float(value))
        except ValueError as e:
            print(f"Error on parameter {value!r}: {e}")
            continue
        break
    x, y, z = coordinates
    return (x, y, z)


def distance(coor1: tuple[float, float, float],
             coor2: tuple[float, float, float]) -> float:
    x1, y1, z1 = coor1
    x2, y2, z2 = coor2
    a = (x2 - x1) ** 2
    b = (y2 - y1) ** 2
    c = (z2 - z1) ** 2
    return math.sqrt(a + b + c)


def main() -> None:
    centre = (0.0, 0.0, 0.0)

    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    coor1 = get_player_pos()
    print(f"Got a first tuple: {coor1}\n"
          f"It includes: X={coor1[0]}, Y={coor1[1]}, Z={coor1[2]}")
    print(f"Distance to center: {distance(coor1, centre):.4f}\n")
    print("Get a second set of coordinates")
    coor2 = get_player_pos()
    print(f"Distance between the 2 sets of coordinates: "
          f"{distance(coor1, coor2):.4f}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nBye.")
