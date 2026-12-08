from collections.abc import AsyncIterator
from contextlib import AbstractAsyncContextManager


async def loop(xs: AsyncIterator[int]) -> None:
    async for x in xs:
        if x:
            print(x)


async def comprehension(xs: AsyncIterator[int]) -> list[int]:
    return [x async for x in xs if x]


async def with_block(cm: AbstractAsyncContextManager[int], a: bool) -> None:
    async with cm as value:
        if a:
            print(value)


def sync_loop(xs: list[int]) -> None:
    for x in xs:
        if x:
            print(x)
