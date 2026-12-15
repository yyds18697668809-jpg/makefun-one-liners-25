import os

# Cheerful, faintly smug appliance voice; ends with a period.
# No snooze material: the alarm has gossiped to the coffee machine,
# so the whole kitchen is now in on the morning.
LINE = (
    "5:00. I have already told the coffee machine you are coming, "
    "and now it is judging you too. Up you get."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
