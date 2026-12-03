# Python - Async Comprehension

Asynchronous generators and comprehensions in Python using `asyncio`.

## Tasks

- `0-async_generator.py`: Implement the asynchronous generator `async_generator()`. It waits one second and yields a random number between 0 and 10 ten times.
- `1-async_comprehension.py`: coroutine `async_comprehension()` that uses an async comprehension over `async_generator` to collect and return ten random numbers.
- `2-measure_runtime.py`: coroutine `measure_runtime()` that runs `async_comprehension` four times in parallel with `asyncio.gather` and returns the total runtime.

## Requirements

- Python 3.8 on Ubuntu 20.04 LTS
- `pycodestyle` 2.5.x style
- All functions must be type-annotated and documented.
- All files must be executable and end with a newline.
