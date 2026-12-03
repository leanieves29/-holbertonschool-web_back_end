#!/usr/bin/env python3
"""Module that measures the average runtime of wait_n per coroutine."""
import asyncio
import time

wait_n = __import__('1-concurrent_coroutines').wait_n


def measure_time(n: int, max_delay: int) -> float:
    """Return the average time per coroutine taken by wait_n(n, max_delay)."""
    start: float = time.perf_counter()
    asyncio.run(wait_n(n, max_delay))
    total_time: float = time.perf_counter() - start
    return total_time / n
