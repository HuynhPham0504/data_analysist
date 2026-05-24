import time
import matplotlib.pyplot as plt

# 1. Binary Representation

# Recursive
def binary_recursive(n):
    if n == 0:
        return ""
    return binary_recursive(n // 2) + str(n % 2)

# Non-recursive
def binary_iterative(n):
    if n == 0:
        return "0"
    result = ""
    while n > 0:
        result = str(n % 2) + result
        n //= 2
    return result


# 2. Prime Factorization

# Recursive
def factor_recursive(n, d=2, result=None):
    if result is None:
        result = []
    if n == 1:
        return result
    if n % d == 0:
        result.append(d)
        return factor_recursive(n // d, d, result)
    else:
        return factor_recursive(n, d + 1, result)

# Iterative
def factor_iterative(n):
    result = []
    d = 2
    while n > 1:
        while n % d == 0:
            result.append(d)
            n //= d
        d += 1
    return result


# 3. Fibonacci

# Recursive (slow)
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)

# Iterative
def fib_iterative(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


# 4. Tower of Hanoi

# Recursive
def hanoi_recursive(n, source, target, auxiliary, moves):
    if n == 1:
        moves.append((source, target))
        return
    hanoi_recursive(n - 1, source, auxiliary, target, moves)
    moves.append((source, target))
    hanoi_recursive(n - 1, auxiliary, target, source, moves)

# Iterative (simulation using stack)
def hanoi_iterative(n, source, target, auxiliary):
    stack = [(n, source, target, auxiliary)]
    moves = []

    while stack:
        n, source, target, auxiliary = stack.pop()
        if n == 1:
            moves.append((source, target))
        else:
            stack.append((n - 1, auxiliary, target, source))
            stack.append((1, source, target, auxiliary))
            stack.append((n - 1, source, auxiliary, target))
    return moves


# Timing & Comparison

def measure_time(func, *args):
    start = time.time()
    func(*args)
    return time.time() - start


# Run Experiments

def run_tests():
    sizes = [5, 10, 15, 20]

    # Fibonacci timing (clear difference)
    rec_times = []
    ite_times = []

    for n in sizes:
        rec_times.append(measure_time(fib_recursive, n))
        ite_times.append(measure_time(fib_iterative, n))

    # Plot
    plt.figure()
    plt.plot(sizes, rec_times, label="Recursive Fibonacci")
    plt.plot(sizes, ite_times, label="Iterative Fibonacci")
    plt.xlabel("n")
    plt.ylabel("Time (seconds)")
    plt.title("Recursion vs Iteration (Fibonacci)")
    plt.legend()
    plt.show()


# Main Demo

if __name__ == "__main__":
    n = 10

    print("Binary Recursive:", binary_recursive(n))
    print("Binary Iterative:", binary_iterative(n))

    print("\nFactor Recursive:", factor_recursive(60))
    print("Factor Iterative:", factor_iterative(60))

    print("\nFibonacci Recursive:", fib_recursive(10))
    print("Fibonacci Iterative:", fib_iterative(10))

    moves = []
    hanoi_recursive(3, 'A', 'C', 'B', moves)
    print("\nHanoi Recursive Moves:", moves)

    print("Hanoi Iterative Moves:", hanoi_iterative(3, 'A', 'C', 'B'))

    # Run performance test
    run_tests()