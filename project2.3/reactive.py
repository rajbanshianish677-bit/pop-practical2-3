# Using the RxPY library concept
from rx import of, operators as ops


# A stream of data (Observable)
source = of(1, 2, 3, 4, 5)

# Reactive pipeline: Filter even numbers, then square them
source.pipe(
    ops.filter(lambda x: x % 2 == 0),
    ops.map(lambda x: x * x)
).subscribe(
    on_next=lambda i: print(f"Received: {i}"),
    on_error=lambda e: print(f"Error: {e}"),
    on_completed=lambda: print("Stream finished!")
)