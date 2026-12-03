#!/usr/bin/env python3
"""Module with a coroutine that collects values with an async comprehension."""
from typing import List

async_generator = __import__('0-async_generator').async_generator


async def async_comprehension() -> List[float]:
    """Collect ten random numbers using an async comprehension."""
    return [number async for number in async_generator()]
