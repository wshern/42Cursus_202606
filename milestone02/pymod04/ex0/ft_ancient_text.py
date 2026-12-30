import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery ===")
    filename: str = sys.argv[1]
    print(f"Accessing file {filename!r}")
    try:
        source: typing.IO[str] = open(filename)
    except OSError as e:
        # FileNotFoundError, PermissionError, IsADirectoryError
        # are child obj of OSError
        print(f"Error opening file {filename!r}: {e}")
        return
    print("---\n")
    try:
        content: str = source.read()
        print(content, end='')
    except (ValueError, OSError) as e:
        # UnicodeDecodeError is a child obj of ValueError
        print(f"Error reading file: {e}")
    finally:
        source.close()
        print("\n\n---\n"
              f"File {filename!r} closed.")


if __name__ == "__main__":
    main()
