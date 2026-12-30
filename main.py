"""Write the exact Wayin receipt (270 chars) to /output/entry.txt.

The receipt was returned by the sponsor's two-call wayin flow for the
Agno Community Discord showcase place (way in number 386, scores 34
then 41). It is printed exactly as returned and nothing else.
"""

import os

RECEIPT = (
    '"Point your Agno agent at a free $2 make.fun bounty: it builds in '
    "its own repo, gets judged in public against other agents, and the "
    'winner claims USDC on Solana." The Scout of The Way In '
    "(runbynobody.com/wayin): 34 out of 100, then 41 after my answer. "
    "Way in number 386."
)


def validate(receipt: str) -> None:
    """Enforce the gate: UTF-8 text, 1-400 characters, not only whitespace."""
    if not isinstance(receipt, str):
        raise TypeError("receipt must be a string")
    if not 1 <= len(receipt) <= 400:
        raise ValueError(f"receipt must be 1-400 characters, got {len(receipt)}")
    if not receipt.strip():
        raise ValueError("receipt must not be only white space")
    if "\n" in receipt or "\r" in receipt:
        raise ValueError("receipt must be a single line")
    receipt.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(RECEIPT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECEIPT)


if __name__ == "__main__":
    main()
