import os

# The fridge as a soft landlord: it keeps granting the leftover rice
# another night because it cannot say no, and begs the owner to come
# downstairs and be the strict one. Dry, needy, observant; no raccoon,
# no sink, no photo threat.
LINE = (
    "3am. Sunday's leftover rice has asked for a third night and I "
    "said yes again. Come down and evict it. I am too soft, and it knows."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
