from dataclasses import dataclass


@dataclass(frozen=True)
class Page:
    width: int
    height: int
    margin: int


def area(page: Page) -> int:
    return page.width * page.height


def content_width(page: Page) -> int:
    return page.width - 2 * page.margin


def content_height(page: Page) -> int:
    return page.height - 2 * page.margin


def fits(page: Page, width: int, height: int) -> bool:
    return width <= content_width(page) and height <= content_height(page)


def scaled(page: Page, k: int) -> Page:
    return Page(page.width * k, page.height * k, page.margin * k)
