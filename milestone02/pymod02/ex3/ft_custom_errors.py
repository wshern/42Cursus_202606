#!/usr/bin/env python3

class GardenError(Exception):
    def __init__(self, msg: str = "Unknown Garden Error") -> None:
        super().__init__(msg)


class PlantError(GardenError):
    def __init__(self, msg: str = "Unknown Plant Error") -> None:
        super().__init__(msg)


class WaterError(GardenError):
    def __init__(self, msg: str = "Unknown Water Error") -> None:
        super().__init__(msg)


def garden_ops(value: str) -> None:
    if value == "plant":
        raise PlantError("The tomato plant is wilting!")
    if value == "water":
        raise WaterError("Not enough water in the tank!")


def test_error() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    print("Testing PlantError...")
    try:
        garden_ops("plant")
    except PlantError as e:
        print(f"Caught PlantError: {e}\n")

    print("Testing WaterError...")
    try:
        garden_ops("water")
    except WaterError as e:
        print(f"Caught WaterError: {e}\n")

    print("Testing catching all garden errors...")
    try:
        garden_ops("plant")
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    try:
        garden_ops("water")
    except GardenError as e:
        print(f"Caught GardenError: {e}")

    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    test_error()
