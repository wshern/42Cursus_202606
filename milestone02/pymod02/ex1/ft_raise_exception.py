#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    temp_nbr = int(temp_str)
    if temp_nbr > 40:
        raise ValueError(f"{temp_nbr}°C is too hot for plants (max 40°C)")
    elif temp_nbr < 0:
        raise ValueError(f"{temp_nbr}°C is too cold for plants (min 0°C)")
    return temp_nbr


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===")
    for value in ["25", "abc", "100", "-50"]:
        print(f"Input data is '{value}'")
        try:
            temp = input_temperature(value)
            print(f"Temperature is now {temp}°C\n")
        except ValueError as e:
            print(f"Caught input_temperature error: {e}\n")
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
