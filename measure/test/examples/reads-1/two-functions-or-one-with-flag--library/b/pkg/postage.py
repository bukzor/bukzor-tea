def postage(grams: int, parcel: bool) -> int:
    if parcel:
        return 90 + grams * 3
    else:
        return 50 + grams * 2
