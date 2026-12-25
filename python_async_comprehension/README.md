# Python - Async Comprehension

Asynchronous generators and async comprehensions in Python, run concurrently with `asyncio.gather`.

## Project

- **Program:** Holberton School, Full-Stack Software Engineering
- **Topic:** Async generators, async comprehensions and concurrency
- **Tools used:** Python 3.8, `asyncio`, `random`, `time`, `pycodestyle`

## Files

| File | Description |
| --- | --- |
| [README.md](./README.md) | Overview of this project |
| [0-async_generator.py](./0-async_generator.py) | `async_generator` yields ten random numbers, one second apart |
| [1-async_comprehension.py](./1-async_comprehension.py) | `async_comprehension` collects the ten numbers into a list |
| [2-measure_runtime.py](./2-measure_runtime.py) | `measure_runtime` times four comprehensions run together |

## Usage

Run these from this folder. Each takes about 10 seconds:

```bash
python3 -c "import asyncio; print(asyncio.run(__import__('1-async_comprehension').async_comprehension()))"
python3 -c "import asyncio; print(asyncio.run(__import__('2-measure_runtime').measure_runtime()))"
```

## Author

**Lea** · [GitHub: leanieves29](https://github.com/leanieves29)
Holberton School · Full-Stack Software Engineering
