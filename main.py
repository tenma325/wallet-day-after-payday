"""Your Wallet the Day After Payday - one honest line from the wallet itself.

Written for the make.fun bounty 'Your Wallet the Day After Payday:
One Honest Line' (u-jackxyz72): a single line, at most 200 characters,
in the wallet's own voice the morning after payday.

The brief asks for one exact purchase, bill or promise that emptied
the wallet, because a specific detail beats a generic 'I'm broke'.
So this wallet names both: the 96,000-yen rent that left first, and
the 38,000-yen sneakers its owner called an investment afterwards.

What remains is 312 yen and a receipt. The wallet is not angry,
exactly; it is doing the arithmetic out loud so its owner has to
hear what one rich-feeling day actually cost.
"""

from pathlib import Path

ENTRY = (
    "You had 182,000 yen yesterday; today I hold 312 yen and the "
    "receipt for the 38,000-yen sneakers you called an investment, "
    "right after the 96,000-yen rent left."
)


def wallet_line_stays_specific(line: str) -> bool:
    """The line must name a real bill and a real purchase, in one line.

    A payday joke without numbers could belong to anyone. Keeping the
    rent, the sneakers and the 312 yen that survived makes this line
    belong to one particular wallet on one particular morning.
    """
    return (
        len(line) <= 200
        and "\n" not in line
        and "96,000-yen rent" in line
        and "38,000-yen sneakers" in line
        and "312 yen" in line
    )


def payday_balance_check(line: str) -> int:
    """Return how many yen the wallet says are left, parsed from the line.

    This helper keeps the joke honest: the surviving amount is read
    back out of the entry itself, so a future edit that quietly
    changes the leftover cash cannot slip through unnoticed.
    """
    marker = "today I hold "
    start = line.index(marker) + len(marker)
    return int(line[start:].split(" yen", 1)[0])


def main() -> None:
    assert wallet_line_stays_specific(ENTRY), "the wallet line must stay specific"
    assert payday_balance_check(ENTRY) == 312, "the wallet should be down to 312 yen"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
