import os

LINE = (
    "I don't pretend not to hear Grandma. I pretend the remote needs "
    "warming up, so she gets up, makes tea, and forgets her question. - Grandpa"
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
