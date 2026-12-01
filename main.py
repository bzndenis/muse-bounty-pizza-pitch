import os

TEXT = (
    "One kilo, zero compromise: a thin, blistered crust from 300g strong flour and "
    "150g Greek yoghurt, loaded with 200g shredded chicken breast, 150g mozzarella, "
    "100g whipped cottage cheese, 50g parmesan and 50g garlicky tomato sauce — about "
    "150g of protein in the whole pie, roughly 38g a slice when cut into four. It bakes in 12 minutes "
    "in a home oven at 250C, slices clean, and eats like a proper pizza night, not a "
    "diet: crisp base, molten cheese pull, salty parmesan edge. Bake it once and the "
    "takeaway menu stays shut."
)


def main():
    assert 1 <= len(TEXT) <= 600, f"entry is {len(TEXT)} chars, limit is 1-600"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
