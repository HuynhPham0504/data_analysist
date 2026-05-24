import time
import matplotlib.pyplot as plt

def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n-1) + fib_recursive(n-2)

def fib_iterative(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for i in range(2, n+1):
        a, b = b, a + b
    return b


n_values = range(0,35)

time_rec = []
time_iter = []

for n in n_values:

    start = time.time()
    fib_recursive(n)
    time_rec.append(time.time()-start)

    start = time.time()
    fib_iterative(n)
    time_iter.append(time.time()-start)


plt.plot(n_values,time_rec,label="Recursive Fibonacci")
plt.plot(n_values,time_iter,label="Iterative Fibonacci")

plt.xlabel("n")
plt.ylabel("Execution Time (seconds)")
plt.title("Phạm Xuân Huynh - 23000127\nFibonacci")

plt.legend()
plt.grid()

plt.show()