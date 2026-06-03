import asyncio
import time
from concurrent.futures import ThreadPoolExecutor

def check_stock(item):
    print(f"checking {item} in stcok.......")
    time.sleep(3)
    return f"{item} stock :42"

async def main():
    asyncio.get_running_loop