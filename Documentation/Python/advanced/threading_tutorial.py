from threading import Thread, Lock, current_thread
from queue import Queue
import os
import time

"""Threads: An entity within a process that can be scheduled (also known as "lightweight process")
A process can spawn multiple threads.

+ All threads within a process share the same memory
+ Lightweight
+ Starting a thread is faster than starting a process
+ Great for I/O-bound tasks

- Threading is limited by GIL: Only one thread at a time
- No effect for CPU-bound tasks
- Not interruptable/killable
- Careful with race condition"""

# database_value = 0

# def increase(lock):
#     global database_value

#     with lock:
#         local_copy = database_value

#         # processing
#         local_copy += 1
#         time.sleep(0.1)
#         database_value = local_copy


# if __name__ == "__main__":
#     lock = Lock()
#     print("start value", database_value)

#     thread1 = Thread(target = increase, args = (lock,))
#     thread2 = Thread(target = increase, args = (lock,))

#     thread1.start()
#     thread2.start()

#     thread1.join()
#     thread2.join()

#     print("end value", database_value)
    
#     print("end main")

def worker(q, lock):
    while True:
        value = q.get()

        # processing..
        with lock:
            print(f"in {current_thread().name} got {value}")
        q.task_done()

        # if ...:
        #     break # if daemon thread is false

if __name__ == "__main__":
    q = Queue()
    lock = Lock()

    num_threads = 10

    for i in range(num_threads):
        thread = Thread(target = worker, args = (q, lock))
        thread.daemon = True # background thread that dies after main thread dies
        thread.start()

    for i in range(1, 21):
        q.put(i)

    q.join()

    print("end main")
