import asyncio
import random


async def produer(queue: asyncio.Queue, user_id: int):
    delay = random.uniform(0.5, 2.0)
    print(f"Producer: fetching user by {user_id=}...")
    await asyncio.sleep(delay)
    user = {"id": user_id, "name": f"User{user_id}"}
    print(f"Producer: fetched user with {user_id=} (done in {delay:.1f}s)")
    await queue.put(user)
    await asyncio.sleep(0)

async def consumer(queue):
    while True:
        user = await queue.get()
        if user is None:
            break
        print(f"Consumer: retrieving posts for {user['name']}...")
        await asyncio.sleep(0)

async def main():
    queue = asyncio.Queue()
    user_ids = [1, 2, 3]

    await asyncio.gather(
        *[produer(queue, user_id) for user_id in user_ids],
        *[consumer(queue) for _ in user_ids],
    )


if __name__ == "__main__":
    asyncio.run(main())
