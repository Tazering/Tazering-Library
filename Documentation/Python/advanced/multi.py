"""
Process: An instance of a program (e.g a Python interpreter)

+ Takes advantage of multiple CPUs and cores
+ Separate memory space -> Memory is not shared between processes
+ Great for CPU-bound processing
+ New process is tated independently from other processes
+ Processes are interruptable/killable
+ One GIL for each process -> avoids GIL limitation

- Heavyweight
- Starting a process is slower than tarting a thread.
- More memory
- IPC (inter-process communication) is more complicated

GIL: Global Interpreter Lock
- A lock that allows only one thread at a time to execute in Python

- Needed in CPython because memory management is not thread-safe

- Avoid:
    - Use multiprocessing
    - Use a different, free-threaded Python implementation (Jython, IronPython)
    - use Python as a wrapper for third-party libraries (C/C++) -> numpy, scipy
"""

from multiprocessing import Process, Value, Array, Lock, Pool
from multiprocessing import Queue
import os
import time

NUM_CPU = os.cpu_count()

processes = []
num_processes = NUM_CPU

sqr_num = lambda x : x ** 2

def add_100(numbers, lock):
    for i in range(100):
        time.sleep(0.01)
        
        for i in range(len(numbers)):
            with lock:
                numbers[i] += 1

def square(numbers, queue):
    for i in numbers:
        queue.put(i * i)

def make_negative(numbers, queue):
    for i in numbers:
        queue.put(-1 * i)

def cube(number):
    return number * number * number


if __name__ == '__main__':


    numbers = range(10)
    pool = Pool()

    # map, apply, join, close
    result = pool.map(cube, numbers) # automatically allocate processes
    # pool.apply(cube, numbers[0])

    pool.close()
    pool.join()
    print(result)

    # numbers = range(1, 6)
    # q = Queue()
    
    # p1 = Process(target = square, args = (numbers, q))
    # p2 = Process(target = make_negative, args = (numbers, q))

    # p1.start()
    # p2.start()

    # p1.join()
    # p2.join()

    # while not q.empty():
    #     print(q.get())



    # shared_array = Array("d", [0.0, 100.0, 200.0])
    # lock = Lock()
    # print("Array at beginnning is", shared_array[:])

    # p1 = Process(target = add_100, args = (shared_array, lock))
    # p2 = Process(target = add_100, args = (shared_array, lock))
    
    # p1.start()
    # p2.start()

    # p1.join()
    # p2.join()

    # print("number at end is", shared_array[:])


