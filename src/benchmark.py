import time
import random
from multiprocessing import Pool, cpu_count


def generate_matrix(rows, cols):
    return [[random.randint(1, 10) for _ in range(cols)] for _ in range(rows)]


def sequential(A, B):
    rows_A = len(A)
    cols_A = len(A[0])
    cols_B = len(B[0])

    result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]

    for i in range(rows_A):
        for j in range(cols_B):
            for k in range(cols_A):
                result[i][j] += A[i][k] * B[k][j]

    return result


def calculate_row(args):
    row, B = args
    return [sum(a * b for a, b in zip(row, col)) for col in zip(*B)]


def parallel(A, B):
    with Pool(cpu_count()) as pool:
        return pool.map(calculate_row, [(row, B) for row in A])


if __name__ == "__main__":

    matrix_sizes = [100, 200, 300, 400, 500]

    print("\n===== PARALLEL MATRIX MULTIPLICATION BENCHMARK =====")

    results = []

    for size in matrix_sizes:

        print(f"\nTesting Matrix Size {size}x{size}")

        A = generate_matrix(size, size)
        B = generate_matrix(size, size)

        start = time.time()
        sequential(A, B)
        seq_time = time.time() - start

        start = time.time()
        parallel(A, B)
        par_time = time.time() - start

        speedup = seq_time / par_time

        results.append((size, seq_time, par_time, speedup))

        print(f"Sequential : {seq_time:.4f}s")
        print(f"Parallel   : {par_time:.4f}s")
        print(f"Speedup    : {speedup:.2f}x")

    print("\n================ FINAL SUMMARY ================\n")

    print(
        f"{'Size':<10}"
        f"{'Sequential':<15}"
        f"{'Parallel':<15}"
        f"{'Speedup':<10}"
    )

    print("-" * 50)

    for size, seq_time, par_time, speedup in results:
        print(
            f"{size:<10}"
            f"{seq_time:<15.4f}"
            f"{par_time:<15.4f}"
            f"{speedup:<10.2f}"
        )