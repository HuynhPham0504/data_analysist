

# In[2]:


import matplotlib.ticker as ticker
import random
import time
import matplotlib.pyplot as plt
import sys
sys.setrecursionlimit(10**7)

# =========================
# Bộ đếm
# =========================
class Counter:
    def __init__(self):
        self.comparisons = 0
        self.swaps = 0

# =========================
# Sorting Algorithms
# =========================
def bubble_sort(a, cnt):
    n = len(a)
    for i in range(n):
        for j in range(0, n - i - 1):
            cnt.comparisons += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                cnt.swaps += 1

def selection_sort(a, cnt):
    n = len(a)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            cnt.comparisons += 1
            if a[j] < a[min_idx]:
                min_idx = j
        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
            cnt.swaps += 1

def insertion_sort(a, cnt):
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            cnt.comparisons += 1
            if a[j] > key:
                a[j + 1] = a[j]
                cnt.swaps += 1
                j -= 1
            else:
                break
        a[j + 1] = key

def merge_sort(a, cnt):
    if len(a) <= 1:
        return a

    mid = len(a) // 2
    left = merge_sort(a[:mid], cnt)
    right = merge_sort(a[mid:], cnt)

    return merge(left, right, cnt)

def merge(left, right, cnt):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        cnt.comparisons += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
        cnt.swaps += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort(a, cnt):
    def _quick(l, r):
        if l >= r:
            return
        pivot = a[r]
        i = l - 1
        for j in range(l, r):
            cnt.comparisons += 1
            if a[j] <= pivot:
                i += 1
                a[i], a[j] = a[j], a[i]
                cnt.swaps += 1
        a[i + 1], a[r] = a[r], a[i + 1]
        cnt.swaps += 1
        _quick(l, i)
        _quick(i + 2, r)

    _quick(0, len(a) - 1)

def heap_sort(a, cnt):
    def heapify(n, i):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2

        if l < n:
            cnt.comparisons += 1
            if a[l] > a[largest]:
                largest = l

        if r < n:
            cnt.comparisons += 1
            if a[r] > a[largest]:
                largest = r

        if largest != i:
            a[i], a[largest] = a[largest], a[i]
            cnt.swaps += 1
            heapify(n, largest)

    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    for i in range(n - 1, 0, -1):
        a[0], a[i] = a[i], a[0]
        cnt.swaps += 1
        heapify(i, 0)

# =========================
# Benchmark
# =========================
def benchmark(sort_func, data):
    cnt = Counter()
    a = data.copy()
    start = time.perf_counter()
    result = sort_func(a, cnt)
    if result is not None:
        a = result
    end = time.perf_counter()
    return cnt.comparisons, cnt.swaps, end - start

# =========================
# Main Experiment
# =========================
Ns = [100, 1000, 10000, 100000]
algorithms = {
    "Bubble": bubble_sort,
    "Selection": selection_sort,
    "Insertion": insertion_sort,
    "Merge": merge_sort,
    "Quick": quick_sort,
    "Heap": heap_sort
}

results_time = {name: [] for name in algorithms}

for N in Ns:
    print(f"\nN = {N}")
    data = [random.randint(1, 10**5) for _ in range(N)]

    for name, algo in algorithms.items():
        if N >= 10000 and name in ["Bubble", "Selection", "Insertion"]:
            results_time[name].append(None)
            print(f"{name}: Skip")
            continue

        comps, swaps, t = benchmark(algo, data)
        results_time[name].append(t)
        print(f"{name:10s} | time={t:.4f}s | comps={comps} | swaps={swaps}")

# =========================
# Plot
# =========================
plt.figure(figsize=(14, 8))

linestyles = ['-', '--', '-.', ':']
markers = ['o', 's', '^', 'D', 'v', 'P', 'X', '*']

for idx, (name, times) in enumerate(results_time.items()):
    x, y = [], []
    for i in range(len(Ns)):
        if times[i] is not None:
            x.append(Ns[i])
            y.append(times[i])

    plt.plot(
        x, y,
        linestyle=linestyles[idx % len(linestyles)],
        marker=markers[idx % len(markers)],
        linewidth=2,
        markersize=7,
        label=name
    )

plt.xscale("log")
plt.yscale("log")

ax = plt.gca()

# Grid kiểu khác hẳn
ax.grid(True, which="major", linestyle="-", linewidth=0.8, alpha=0.7)
ax.grid(True, which="minor", linestyle=":", linewidth=0.4, alpha=0.5)

# Tick gọn hơn
ax.tick_params(axis='both', which='major', labelsize=11)
ax.tick_params(axis='both', which='minor', length=3)

plt.xlabel("Kích thước dữ liệu N (thang log)", fontsize=12)
plt.ylabel("Thời gian chạy (giây)", fontsize=12)

plt.title(
    "So sánh hiệu năng các thuật toán sắp xếp\n"
    "Sinh viên: Trần Quốc Ánh – MSSV: 23001580",
    fontsize=14,
    fontweight="bold"
)

# Legend đưa ra ngoài
plt.legend(
    loc="center left",
    bbox_to_anchor=(1.02, 0.5),
    frameon=True,
    title="Thuật toán"
)

plt.tight_layout()
plt.show()


# In[4]:


#a
import time
import random

def multiply_matrices(A, B, n):
    # Khởi tạo ma trận kết quả toàn số 0
    C = [[0 for _ in range(n)] for _ in range(n)]
    
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
    return C

def measure_time():
    sizes = [10, 20, 30, 40, 50]
    print(f"{'Size (n)':<10} | {'Time (seconds)':<15}")
    print("-" * 30)
    
    for n in sizes:
        # Tạo ma trận ngẫu nhiên
        A = [[random.randint(1, 10) for _ in range(n)] for _ in range(n)]
        B = [[random.randint(1, 10) for _ in range(n)] for _ in range(n)]
        
        start_time = time.perf_counter()
        multiply_matrices(A, B, n)
        end_time = time.perf_counter()
        
        duration = end_time - start_time
        print(f"{n:<10} | {duration:.6f}")

# Chạy thử nghiệm đo thời gian
measure_time()

#b
def spiral_order(matrix):
    if not matrix: return []
    res = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1

    while top <= bottom and left <= right:
        for i in range(left, right + 1):
            res.append(matrix[top][i])
        top += 1
        for i in range(top, bottom + 1):
            res.append(matrix[i][right])
        right -= 1
        if top <= bottom:
            for i in range(right, left - 1, -1):
                res.append(matrix[bottom][i])
            bottom -= 1
        if left <= right:
            for i in range(bottom, top - 1, -1):
                res.append(matrix[i][left])
            left += 1
    return res

# --- PHẦN NHẬP LIỆU ---
print("\n--- Nhập ma trận để in xoắn ốc ---")
try:
    rows = int(input("Nhập số hàng: "))
    cols = int(input("Nhập số cột: "))
    
    matrix = []
    print(f"Nhập {rows} dòng (mỗi dòng {cols} số cách nhau bởi dấu cách):")
    for i in range(rows):
        row = list(map(int, input(f"Dòng {i+1}: ").split()))
        matrix.append(row)

    print("\nKết quả in xoắn ốc:")
    print(*spiral_order(matrix), sep=", ")
except ValueError:
    print("Lỗi: Bạn phải nhập số nguyên!")

