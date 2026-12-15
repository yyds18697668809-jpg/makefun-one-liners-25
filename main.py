import os

# A small vivid scene with a self-incriminating deadpan close.
# Avoids the saturated clusters: animal negotiation, five alarms,
# early-arrival panic, door-holding, funeral eulogies, traffic.
LINE = (
    "Sorry I'm late — my neighbour's toddler made me lookout while "
    "she buried a grape in the lift planter. Eleven minutes. "
    "She checked twice that I was still watching."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
