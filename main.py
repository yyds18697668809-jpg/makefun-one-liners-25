import os

# Believable first, funny second: he did join at 9, but spent six
# minutes nodding at his own frozen video tile before realising the
# "call" was just him. No alarm clock, no traffic, no oversleeping.
LINE = (
    "Sorry — I joined at 9 and took notes for six minutes while my "
    "own frozen face stared back. The call was just me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
