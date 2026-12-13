def dues(visits: int, months: int) -> int:
    if visits > 12:
        tier = 30
    else:
        tier = 18
    if months <= 1:
        joining = 15
    else:
        joining = 0
    return tier + joining
