def search(xs: list[int], verbose: bool) -> None:
    for x in xs:
        if x:
            break
    else:
        if verbose:
            print("none")
