import asyncio

async def fetch_data():
    print("Fetching data...")
    await asyncio.sleep(2)  # Non-blocking wait
    print("Data recovered!")
    return {"data": 100}

async def main():
    # Schedule the coroutine
    result = await fetch_data()
    print(f"Result: {result}")

asyncio.run(main())