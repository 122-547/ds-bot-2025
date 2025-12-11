# def get_id(url: str) -> str:
#         return url.split("track/")[1].split("?")[0]

# print(get_id(input()))

# data = {
#     1:{2:3,
#     5:3,
#     3:4}
# }
# # for i in data:  
# #     print(i)
# print(data[[i for i in data][0]])
# a = {1:2}
# b = {2:3}
# c = {}
# c.update()
# c.update()
# print(c)

'''надо выбарть t: t +- d = N, N - натуральное число, f(N): количество делителей <= 3'''

# n = int(input())
# a = [int(i) for i in input().split()]
# k = int(input())
# lr = []
# for i in range(k):
#     # lr = [int(i) for i in input().split()]
#     lr.append((int(i) for i in input().split()))


# a.sort()

# a = [ 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
# parts = (len(a)+20)//20
# l, r = 0, 20 # [0; 10)
# for i in range(parts):
#     print(a[l:r])
#     l = r
#     r += 20

# lists = ["123", "456", "789"]
# position = 0
# while True:
#     text = input()
#     if text == "r":
#         position += 1
#         print(lists[position])
#     if text == "l":
#         position -= 1
#         print(lists[position])
        

# from settings import Settings
# settings = Settings()

# async def main():
#     await settings.init()
#     result = await settings.get_my_votes(1829653229)
#     print(result)

# import asyncio
# asyncio.run(main())
# data = {
#     0:1
# }
# print(data[0])
# print(3/32*100, 5/32*100, 2/32*100)

import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = "8515814547:AAEXeT7MWOwh7qEzHvsvhV1yVffdgpV8C3o"

dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer("Бот работает!")

async def main():
    bot = Bot(TOKEN)
    print("Handlers registered")
    await dp.start_polling(bot)

asyncio.run(main())
