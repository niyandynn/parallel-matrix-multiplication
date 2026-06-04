# Parallel Matrix Multiplication

## Project Overview

This project compares sequential and parallel matrix multiplication using Python multiprocessing.

The purpose of this project is to evaluate the performance improvement achieved through parallel computing techniques on multi-core processors.

Course:
IFB206 - Parallel Computing

Institution:
Institut Teknologi Nasional (ITENAS)

Semester:
Genap 2025/2026

---

## Objectives

- Implement sequential matrix multiplication
- Implement parallel matrix multiplication
- Measure execution time
- Calculate speedup
- Analyze performance differences

---

## Project Structure

```text
parallel-matrix-multiplication/
│
├── src/
│   ├── sequential.py
│   ├── parallel.py
│   └── benchmark.py
│
├── docs/
├── images/
├── README.md
└── requirements.txt
```

---

## Technologies

- Python 3
- Multiprocessing
- VS Code

---

## Sequential Algorithm

The sequential version performs matrix multiplication using three nested loops.

Pseudo code:

```text
for i
    for j
        for k
            result[i][j] += A[i][k] * B[k][j]
```

---

## Parallel Algorithm

The parallel version distributes matrix rows across multiple CPU cores using Python multiprocessing.

Each process calculates one or more rows of the resulting matrix.

---

## Performance Metrics

Performance is evaluated using:

### Execution Time

Measured in seconds.

### Speedup

Formula:

Speedup = Sequential Time / Parallel Time

---

## Experimental Results

Results will be updated after benchmark execution.

| Matrix Size | Sequential (s) | Parallel (s) | Speedup |
|------------|---------------|-------------|---------|
| 100x100 | - | - | - |
| 200x200 | - | - | - |
| 300x300 | - | - | - |
| 400x400 | - | - | - |
| 500x500 | - | - | - |

---

## Conclusion

Parallel computing can significantly reduce execution time for computationally intensive tasks such as matrix multiplication.

However, for smaller workloads, multiprocessing overhead may reduce performance benefits.

As matrix size increases, parallel execution generally becomes more efficient.

---

## Author

Parallel Computing Project

Informatics Study Program

Institut Teknologi Nasional Bandung