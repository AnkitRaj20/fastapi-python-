<!-- Activate venv -->
source venv/bin/activate

<!-- Install fastapi -->
pip install fastapi
pip install "fastapi[standard]"

# Coroutine -> a function that can pause its execution and resume it later

# - A normal function defined using def is a function.
# - An asynchronous function defined using async def is a coroutine function.
# - When you call an asynchronous function, it returns a coroutine object.
# - When that coroutine is executed by an event loop, it can perform asynchronous operations.


<!-- Server Start -->
dev -> fastapi dev
prod -> fastapi run

