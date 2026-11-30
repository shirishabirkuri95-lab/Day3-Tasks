import asyncio
import aiohttp
import time

async def fetch_url(session, url):
    async with session.get(url) as response:
        data = await response.text()
        print(f"Fetched {url} - {len(data)} chars")
        return data

async def main():
    urls = [
        "https://jsonplaceholder.typicode.com/posts/1",
        "https://jsonplaceholder.typicode.com/posts/2",
        "https://jsonplaceholder.typicode.com/posts/3",
    ]
    start = time.time()
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_url(session, url) for url in urls]
        await asyncio.gather(*tasks)
    print(f"Done in {time.time() - start:.2f} sec - Concurrently fetched!")

if __name__ == "__main__":
    asyncio.run(main())
