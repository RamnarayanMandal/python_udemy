from multiprocessing import Process
import time

def cunch_number():
    count = 0
    print("start coounting....")
    
    for _ in range(100_000_000):
        count +=1

    print("end counting.....")

if __name__ == "__main__":
    start = time.time()

    p1 = Process(target=cunch_number)
    p2 = Process(target=cunch_number)

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    end = time.time()
    print(f"time taking for multiprocesing {end-start:2f}")