import asyncio
import websockets


async def sender(websocket):
    while True:
        massage = await asyncio.to_thread(input,"Enter massage: ")
        await websocket.send(massage)

async def receiver(websocket):
    async for message in websocket:
        print(f"\nreceived: {message}")
        print("Enter massage: ", end="", flush=True)

async def client():
    uri = "ws://localhost:8765"
    async with websockets.connect(uri) as websocket:
        prompt = await websocket.recv()
        print(prompt)
        name = input()
        await websocket.send(name)
        await asyncio.gather(
            sender(websocket),
            receiver(websocket)
        )


if __name__ == "__main__":
    asyncio.run(client())