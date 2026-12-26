"""Tall, Tender, Golden - one-line pancake recipe entry, revised."""
import os

RECIPE = (
    "Whisk 250g flour, 2 tsp baking powder, 1 tbsp sugar, salt, 300ml "
    "milk, 1 egg and 30g melted butter until just lumpy; rest 10 minutes, "
    "fry on medium-low until bubbles pop, flip once."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
