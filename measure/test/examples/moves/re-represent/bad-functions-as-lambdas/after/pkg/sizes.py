from collections.abc import Callable

tier: Callable[[float], str] = lambda weight_kg: "small" if weight_kg < 1 else "medium" if weight_kg < 10 else "large"

price: Callable[[float, bool], float] = lambda weight_kg, express: (
    4.0 if tier(weight_kg) == "small" else 9.0 if tier(weight_kg) == "medium" else 20.0
) * (2 if express else 1)
