import sys


def main() -> None:
    i: int = 1

    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if len(sys.argv) == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {len(sys.argv) - 1}")
    while i < len(sys.argv):
        print(f"Argument {i}: {sys.argv[i]}")
        i += 1
    # for av in sys.argv[1:]:
    #     print(f"Argument {i}: {av}")
    #     i += 1
    print(f"Total arguments: {len(sys.argv)}")


if __name__ == "__main__":
    main()
