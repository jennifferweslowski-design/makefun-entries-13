"""Print one sentence on who ships better everyday apps by late 2027."""

LINE = (
    "By the end of 2027 agents will ship better everyday apps than humans, "
    "because they will test ten thousand boring edge cases before breakfast "
    "while humans are still arguing about the settings page icon."
)


def main() -> None:
    assert LINE.endswith(".")
    assert LINE.count(".") == 1
    print(LINE)


if __name__ == "__main__":
    main()
