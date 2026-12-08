def close(a: int, b: bool) -> int:
    try:
        return a + 1
    finally:
        if b:
            print("closed")
