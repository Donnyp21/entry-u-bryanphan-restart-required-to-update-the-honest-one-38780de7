"""Honest restart-required one-liner for make.fun."""


LINE = (
    "Restart required: the update is ready, your 47 tabs are not, "
    "and somehow I'm the one asking for patience."
)


def main() -> None:
    assert len(LINE) <= 160, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
