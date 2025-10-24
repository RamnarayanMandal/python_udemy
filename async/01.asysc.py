import asyncio

async def hello():
    print("hi...........")
    await asyncio.sleep(2)
    print("chai")

asyncio.run(hello())
print("by")

def hello1():
    count = 0
    for _ in range(100000000):
        count+=1
    print(count)

hello1()

print("..........by")
  




