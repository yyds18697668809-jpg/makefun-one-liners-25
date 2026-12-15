import os

# Avoids the saturated commit-message cluster (deleted users, 98%
# green, logging off at 4:59). Angle: the rollback plan is a person,
# and that person is Monday-me, who has not consented.
LINE = (
    "Deploying on Friday is fine. My rollback plan is Monday-me, "
    "and all I left him in the runbook is 'good luck'."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
