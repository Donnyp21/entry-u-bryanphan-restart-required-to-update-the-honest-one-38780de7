"""Restart Required: The Font Fix Waited for Your Tabs.

A one-liner entry for the make.fun restart-required bounty: the honest
update notice every computer owes its owner.
"""

LINE = (
    "Restart required: we waited until you typed your password and opened "
    "all 40 unsaved tabs, because installing this font fix in private "
    "felt too easy."
)


def entry_line() -> str:
    """Return the one-liner exactly as submitted."""
    return LINE


def main() -> None:
    """Print the entry line."""
    print(entry_line())


if __name__ == "__main__":
    main()
