"""One-line entry for the make.fun Friday deploy contest (stdlib only)."""

ENTRY = "Deploying on Friday is just scheduling your weekend plans with production, and production always RSVPs with a 3 a.m. rollback."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
