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


Threads: An entity within a process that can be scheduled (also known as "lightweight process")
A process can spawn multiple threads.

+ All threads within a process share the same memory
+ Lightweight
+ Starting a thread is faster than starting a process
+ Great for I/O-bound tasks

- Threading is limited by GIL: Only one thread at a time
- No effect for CPU-bound tasks
- Not interruptable/killable
- Careful with race condition

GIL: Global Interpreter Lock
- A lock that allows only one thread at a time to execute in Python

- Needed in CPython because memory management is not thread-safe

- Avoid:
    - Use multiprocessing
    - Use a different, free-threaded Python implementation (Jython, IronPython)
    - use Python as a wrapper for third-party libraries (C/C++) -> numpy, scipy
"""

# from multiprocessing import Process
# import os
# import time
# import multiprocessing

# NUM_CPU = os.cpu_count()

# processes = []
# num_processes = NUM_CPU

# sqr_num = lambda x : x ** 2

# def square_numbers():
#     for i in range(100):
#         sqr_num(i)
#         time.sleep(0.1)


# if __name__ == '__main__':

#     # create processes
#     for i in range(num_processes):
#         p = Process(target = square_numbers)
#         processes.append(p)


#     # start
#     for p in processes:
#         p.start()

#     # join
#     for p in processes:
#         p.join()

#     print("end_main")




from threading import Thread
import os
import time

sqr_num = lambda x : x**2

def square_numbers(n = 100):
    for i in range(n):
        sqr_num(i)
        time.sleep(0.1)

if __name__ == "__main__":
    threads = []
    num_threads = 10

    # create a thread
    for i in range(num_threads):
        t = Thread(target=square_numbers, args = [100])
        threads.append(t)

    # stsart
    for t in threads:
        t.start()
    
    # join
    for t in threads:
        t.join()
    
    print("end main")



