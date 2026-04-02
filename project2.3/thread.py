import threading
import time

def print_numbers():
    for i in range(5):
        time.sleep(1)
        print(f"Thread 1: {i}")

def print_letters():
    for char in "ABCDE":
        time.sleep(1)
        print(f"Thread 2: {char}")

# Create threads
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)

# Start execution
t1.start()
t2.start()

# Wait for both to finish
t1.join()
t2.join()
print("Multithreading complete.")