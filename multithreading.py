# multithreading.py
import threading

import time

def print_numbers():
    for i in range(1, 6):
        print(f"Number: {i}")
        time.sleep(1)

def print_letters():
    for letter in ['A', 'B', 'C', 'D', 'E']:
        print(f"Letter: {letter}")
        time.sleep(1)
if __name__ == "__main__":
    # Creating threads
    number_thread = threading.Thread(target=print_numbers)
    letter_thread = threading.Thread(target=print_letters)

    # Starting threads
    number_thread.start()
    letter_thread.start()

    # Waiting for both threads to complete
    number_thread.join()
    letter_thread.join()

    print("Finished printing numbers and letters.")