def tier(weight_kg: float) -> str:
    if weight_kg < 1:
        return "small"
    if weight_kg < 10:
        return "medium"
    return "large"


def price(weight_kg: float, express: bool) -> float:
    size = tier(weight_kg)
    if size == "small":
        base = 4.0
    elif size == "medium":
        base = 9.0
    else:
        base = 20.0
    if express:
        return base * 2
    return base
