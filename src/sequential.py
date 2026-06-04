import random
import time


def generate_matrix(rows, cols):
    return [[random.randint(1, 10) for _ in range(cols)] for _ in range(rows)]


def matrix_multiply(A, B):
    rows_A = len(A)
    cols_A = len(A[0])
    cols_B = len(B[0])

    result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]

    for i in range(rows_A):
        for j in range(cols_B):
            for k in range(cols_A):
                result[i][j] += A[i][k] * B[k][j]

    return result


if __name__ == "__main__":
    size = 300

    print(f"Generating {size}x{size} matrices...")

    A = generate_matrix(size, size)
    B = generate_matrix(size, size)

    start = time.time()

    matrix_multiply(A, B)

    end = time.time()

    print("\n===== SEQUENTIAL RESULT =====")
    print(f"Execution Time: {end - start:.4f} seconds")