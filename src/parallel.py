import random
import time
from multiprocessing import Pool, cpu_count


def generate_matrix(rows, cols):
    return [[random.randint(1, 10) for _ in range(cols)] for _ in range(rows)]


def calculate_row(args):
    row, B = args

    result_row = []

    for col in zip(*B):
        result_row.append(
            sum(a * b for a, b in zip(row, col))
        )

    return result_row


def parallel_matrix_multiply(A, B):
    with Pool(cpu_count()) as pool:
        result = pool.map(
            calculate_row,
            [(row, B) for row in A]
        )

    return result


if __name__ == "__main__":
    size = 300

    print(f"Generating {size}x{size} matrices...")

    A = generate_matrix(size, size)
    B = generate_matrix(size, size)

    start = time.time()

    parallel_matrix_multiply(A, B)

    end = time.time()

    print("\n===== PARALLEL RESULT =====")
    print(f"Execution Time: {end - start:.4f} seconds")