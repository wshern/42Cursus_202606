import sys
import typing


def readfile(filename: str) -> str | None:
    try:
        source: typing.IO[str] = open(filename)
    except OSError as e:
        print(f"[STDERR] Error opening file {filename!r}: {e}",
              file=sys.stderr)
        return None
    print("---\n")
    try:
        content: str = source.read()
        print(content, end='')
    except (ValueError, OSError) as e:
        print(f"[STDERR] Error reading file: {e}", file=sys.stderr)
        return None
    finally:
        source.close()
        print("\n\n---\n"
              f"File {filename!r} closed.")
    return content


def modcontent(content: str) -> str:
    lines: list[str] = content.splitlines()
    modify: list[str] = []
    for line in lines:
        modify.append(line + "#\n")
    result: str = "".join(modify)
    return result


def writefile(filename: str, newcontent: str) -> None:
    print(f"Saving data to {filename!r}")
    try:
        source: typing.IO[str] = open(filename, "w")
    except OSError as e:
        print(f"[STDERR] Error creating file {filename!r}: {e}",
              file=sys.stderr)
        print("Data not saved.")
        return
    try:
        source.write(newcontent)
    except (OSError, ValueError) as e:
        print(f"[STDERR] Error writing into file {filename!r}: {e}",
              file=sys.stderr)
        print("Data not saved.")
        return
    finally:
        source.close()
    print(f"Data saved in file {filename!r}.")


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")

    # open file
    filename: str = sys.argv[1]
    print(f"Accessing file {filename!r}")

    # modify contents
    content: str | None = readfile(filename)
    if content is None:
        return
    result: str = modcontent(content)
    print("\nTransform data:\n"
          "---\n")
    print(result)
    print("---")

    # save to new file
    try:
        print("Enter new file name (or empty): ", end="")
        # flush() to force output the buffer because no \n
        sys.stdout.flush()
        # - readline() without input + Enter returns "\n"
        # Ctrl+D or +C returns ""
        # - rstrip("\n") because the 'Enter' action will also
        # be recorded into as input
        newfile: str = sys.stdin.readline().rstrip("\n")
    except (EOFError, KeyboardInterrupt):
        print("\nProgram stopped")
        return
    if newfile == "":
        print("Not saving data.")
    else:
        writefile(newfile, result)


if __name__ == "__main__":
    main()
