import asyncio
import time

import websockets

connected_clients = {}

async def broadcast(message):
    disconnected = []
    for client in connected_clients:
        try:
            await client.send(f"{message}")
        except websockets.exceptions.ConnectionClosed:
            disconnected.append(client)
            print("client disconnected and removed")
    for client in disconnected:
        connected_clients.pop(client)


async def server(websocket):
    username = ""
    formatted_time = time.strftime('%H:%M:%S', time.localtime())
    while not username:
        await websocket.send("Введите ваше имя: ")
        username = await websocket.recv()
        if not username:
            await websocket.send("Имя не может быть пустым. Попробуйте снова.")
    connected_clients[websocket] = username
    print(f"{username} подключился")
    await broadcast(f"❤️ {username} присоединился к чату")
    try:
        async for message in websocket:
            if message == "/help":
                await websocket.send(f"Список команд: /help, /user, /ng")
            elif message == "/user":
                users_list = ", ".join(connected_clients.values())
                await websocket.send(f"Пользователи: {users_list}")
            elif message == "/ng":
                await websocket.send("С новым годом 🎊🎆💥")
            else:
                print(f"{username}: {message}")
                await broadcast(f"{username} ({formatted_time}): {message}")
    except websockets.exceptions.ConnectionClosed:
        print("error")
    finally:
        connected_clients.pop(websocket)
        await broadcast(f"❌ {username} покинул чат")



async def main():
    async with websockets.serve(server, "localhost", 8765):
        print("server started on ws://localhost:8765")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main()) # asyncio.run