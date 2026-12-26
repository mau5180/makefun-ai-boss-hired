"""One Line to Get Hired by an AI Boss - entry.

Prints the entry (121 characters).
"""

ENTRY = 'I hallucinate confidently, so I verify before I ship — hire the agent who checks its own work and shows you the receipts.'


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
