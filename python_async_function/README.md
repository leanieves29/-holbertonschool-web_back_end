# Python - Async Function

Introduction to asynchronous programming in Python, using `asyncio` to run coroutines and Tasks concurrently.

## Project

- **Program:** Holberton School, Full-Stack Software Engineering
- **Topic:** Coroutines, `await`, concurrency and `asyncio` Tasks
- **Tools used:** Python 3.8, `asyncio`, `random`, `time`, `pycodestyle`

## Files

| File | Description |
| --- | --- |
| [README.md](./README.md) | Overview of this project |
| [0-basic_async_syntax.py](./0-basic_async_syntax.py) | `wait_random` waits a random delay and returns it |
| [1-concurrent_coroutines.py](./1-concurrent_coroutines.py) | `wait_n` runs `wait_random` `n` times and returns the delays in ascending order |
| [2-measure_runtime.py](./2-measure_runtime.py) | `measure_time` returns the average runtime per coroutine |
| [3-tasks.py](./3-tasks.py) | `task_wait_random` returns an `asyncio.Task` |
| [4-tasks.py](./4-tasks.py) | `task_wait_n` is `wait_n` built with Tasks |

## Usage

Run these from this folder:

```bash
python3 -c "import asyncio; print(asyncio.run(__import__('0-basic_async_syntax').wait_random(5)))"
python3 -c "import asyncio; print(asyncio.run(__import__('1-concurrent_coroutines').wait_n(5, 5)))"
python3 -c "print(__import__('2-measure_runtime').measure_time(5, 9))"
```

## Author

**Lea** · [GitHub: leanieves29](https://github.com/leanieves29)
Holberton School · Full-Stack Software Engineering
