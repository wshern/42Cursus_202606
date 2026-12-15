#!/usr/bin/env python3

class GardenError(Exception):
    def __init__(self, msg: str = "Unknown Garden Error") -> None:
        super().__init__(msg)


class PlantError(GardenError):
    def __init__(self, msg: str = "Unknown Plant Error") -> None:
        super().__init__(msg)


def water_plants(plant_name: str) -> None:
    check_name = plant_name.capitalize()
    if check_name != plant_name:
        raise PlantError(f"Invalid plant name to water: {plant_name!r}")
    else:
        print(f"Watering {plant_name}: [OK]")


def test_watering_system() -> None:
    print("=== Garden Watering System ===\n")
    print("Testing valid plants...\n"
          "Opening watering system")
    try:
        for names in ["Tomato", "Lettuce", "Carrots"]:
            water_plants(names)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    finally:
        print("Closing watering system\n")

    print("Testing invalid plants...\n"
          "Opening watering system")
    try:
        for names in ["Tomato", "leTTuCe", "Carrots"]:
            water_plants(names)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system\n")


if __name__ == "__main__":
    test_watering_system()
    print("Cleanup always happens, even with errors!")
