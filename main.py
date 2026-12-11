"""Print one deadpan error message for an everyday human problem."""

LINE = (
    "ERROR 0xBED: Motivation not found; your bed has cached yesterday's "
    "version of you and refuses to refresh."
)


def main() -> None:
    words = LINE.split()
    assert len(words) <= 25, len(words)
    print(LINE)


if __name__ == "__main__":
    main()
