def report(count: int, weight: float) -> None:
    def plural(n: int) -> str:
        if n == 1:
            return ""
        return "s"

    print(f"{count} item{plural(count)}")
    if weight > 10:
        print(f"{weight} kilo{plural(int(weight))}, heavy")
    else:
        print(f"{weight} kilo{plural(int(weight))}")
