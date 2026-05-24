import time
import random
import matplotlib.pyplot as plt

# ======================
# Generate random matrix
# ======================
def generate_matrix(n):
    return [[random.random() for _ in range(n)] for _ in range(n)]

# ======================
# Standard multiplication
# ======================
def standard_mult(A, B):
    n = len(A)
    C = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
    return C

# ======================
# Add & Subtract matrix
# ======================
def add(A, B):
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]

def sub(A, B):
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]

# ======================
# Strassen algorithm
# ======================
def strassen(A, B):
    n = len(A)

    # ⚡ tối ưu: dùng standard khi nhỏ
    if n <= 32:
        return standard_mult(A, B)

    mid = n // 2

    # Chia ma trận
    A11 = [row[:mid] for row in A[:mid]]
    A12 = [row[mid:] for row in A[:mid]]
    A21 = [row[:mid] for row in A[mid:]]
    A22 = [row[mid:] for row in A[mid:]]

    B11 = [row[:mid] for row in B[:mid]]
    B12 = [row[mid:] for row in B[:mid]]
    B21 = [row[:mid] for row in B[mid:]]
    B22 = [row[mid:] for row in B[mid:]]

    # 7 phép nhân Strassen
    M1 = strassen(add(A11, A22), add(B11, B22))
    M2 = strassen(add(A21, A22), B11)
    M3 = strassen(A11, sub(B12, B22))
    M4 = strassen(A22, sub(B21, B11))
    M5 = strassen(add(A11, A12), B22)
    M6 = strassen(sub(A21, A11), add(B11, B12))
    M7 = strassen(sub(A12, A22), add(B21, B22))

    # Ghép kết quả
    C11 = add(sub(add(M1, M4), M5), M7)
    C12 = add(M3, M5)
    C21 = add(M2, M4)
    C22 = add(sub(add(M1, M3), M2), M6)

    C = []
    for i in range(mid):
        C.append(C11[i] + C12[i])
    for i in range(mid):
        C.append(C21[i] + C22[i])

    return C

# ======================
# Measure time (average)
# ======================
def measure_time(func, A, B, repeat=3):
    total = 0
    for _ in range(repeat):
        start = time.time()
        func(A, B)
        total += (time.time() - start)
    return total / repeat

# ======================
# Main experiment
# ======================
sizes = [2, 4, 8, 16, 32, 64, 128]

time_standard = []
time_strassen = []

for n in sizes:
    print(f"Running n = {n} ...")

    A = generate_matrix(n)
    B = generate_matrix(n)

    t1 = measure_time(standard_mult, A, B)
    t2 = measure_time(strassen, A, B)

    time_standard.append(t1)
    time_strassen.append(t2)

# ======================
# Plot
# ======================
plt.figure()
plt.plot(sizes, time_standard, marker='o', label='Standard')
plt.plot(sizes, time_strassen, marker='o', label='Strassen')

plt.xlabel("Matrix size")
plt.ylabel("Time (seconds)")
plt.title("Phạm Xuân Huynh - 23000127")

plt.legend()
plt.grid()
plt.show()