import threading

lock_a = threading.Lock()
lock_b = threading.Lock()


def task1():
    with lock_a:
        print("Task 1 acquired lock a")
        with lock_b:
            print("Task 1 acquired lock b")

def task2():
    with lock_b:
        print("Task 2 acquired lock b")
        with lock_a:
            print("Task 2 acquired lock a")

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()

# deadlock can occur if task1 acquires lock_a and task2 acquires lock_b simultaneously,
# causing both threads to wait indefinitely for each other to release the locks.
# define deadlock:- a situation in concurrent programming where two or more threads are blocked forever,each waiting for the other to release a resource.