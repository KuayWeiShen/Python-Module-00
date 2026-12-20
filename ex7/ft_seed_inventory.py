def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    allowed_units = ("packets", "grams", "area")
    if unit not in allowed_units:
        print("Unknown unit type")
    if unit == "packets":
        print(
            f"{seed_type.capitalize()} seeds: {quantity} packets available)"
            )
    elif unit == "grams":
        print(
            f"{seed_type.capitalize()} seeds: {quantity} grams total"
            )
    elif unit == "area":
        print(
            f"{seed_type.capitalize()} seeds: covers {quantity} square meters"
            )
