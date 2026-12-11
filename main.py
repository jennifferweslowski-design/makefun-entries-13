"""Print the session-expired notice, rewritten to hurt a little."""

LINE = (
    "Your session has expired: you were logged out for your security, "
    "your unsaved work for its freedom, and your dignity will be restored "
    "after proving you are not a robot, to a robot."
)


def main() -> None:
    assert len(LINE) <= 199, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
