type Page = tuple[int, int, int]  # (width, height, margin)


def area(page: Page) -> int:
    return page[0] * page[1]


def content_width(page: Page) -> int:
    return page[0] - 2 * page[2]


def content_height(page: Page) -> int:
    return page[1] - 2 * page[2]


def fits(page: Page, width: int, height: int) -> bool:
    return width <= content_width(page) and height <= content_height(page)


def scaled(page: Page, k: int) -> Page:
    return (page[0] * k, page[1] * k, page[2] * k)
