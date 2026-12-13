def firing(load: int) -> int:
    if load > 40:
        heat = 300
    else:
        heat = 240
    if heat > 280:
        soak = heat + 30
    else:
        soak = heat + 15
    if soak > 320:
        cool = soak + 60
    else:
        cool = soak + 45
    if cool > 370:
        return cool + 20
    else:
        return cool + 10
