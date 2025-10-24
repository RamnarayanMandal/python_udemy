import threading
import time

def take_order():
    for i in range(1,4):
        print(f"Taking order for # {i}")
        time.sleep(1)

def brew_chai():
    for i in range(1,4):
        print(f"Brewing chai #{i}")
        time.sleep(2)

# create threads

order_thread = threading.Thread(target=take_order)
brew_thread = threading.Thread(target=brew_chai)

order_thread.start()
brew_thread.start()

#wain for both finish

order_thread.join()
brew_thread.join()

print(f"all order taken and chai brewed")