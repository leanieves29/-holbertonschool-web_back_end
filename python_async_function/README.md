# Python - Async Function

Introduction to asynchronous programming in Python using `asyncio`.

## Tasks

- `0-basic_async_syntax.py`: implement the coroutine `wait_random(max_delay=10)`. It waits for a random float delay between 0 and `max_delay` seconds, then returns the delay.
- `1-concurrent_coroutines.py`: coroutine `wait_n(n, max_delay)` that runs `wait_random` `n` times concurrently and returns the delays in ascending order.
- `2-measure_runtime.py`: function `measure_time(n, max_delay)` that measures the total runtime of `wait_n` and returns the average time per coroutine.
- `3-tasks.py`: regular function `task_wait_random(max_delay)` that returns an `asyncio.Task` wrapping `wait_random`.
- `4-tasks.py`: coroutine `task_wait_n(n, max_delay)` that runs `task_wait_random` `n` times and returns the delays in ascending order.

## Requirements

- Python 3.8 on Ubuntu 20.04 LTS
- `pycodestyle` 2.5.x style
- All functions must be type-annotated and documented
- All files must be executable and end with a newline
