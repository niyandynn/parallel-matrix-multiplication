## Experimental Results

Benchmark tests were executed on several matrix sizes to compare sequential and parallel matrix multiplication performance.

### Benchmark Result

![Benchmark Result](images/benchmark-result.png)

### Result Table

| Matrix Size | Sequential (s) | Parallel (s) | Speedup |
|------------|---------------|--------------|---------|
| 100x100 | 0.5510 | 0.7257 | 0.76x |
| 200x200 | 4.2545 | 1.5522 | 2.74x |
| 300x300 | 14.3311 | 2.5530 | 5.61x |
| 400x400 | 108.0146 | 8.9223 | 12.11x |
| 500x500 | 71.6625 | 11.9441 | 6.00x |

### Analysis

- For small matrices (100x100), parallel execution is slower due to multiprocessing overhead.
- Starting from 200x200 matrices, parallel execution becomes significantly faster than sequential execution.
- The best performance improvement was achieved at matrix size 400x400 with a speedup of 12.11x.
- Results demonstrate that multiprocessing is more effective for computationally intensive workloads.
- As matrix size increases, the benefit of parallel processing becomes more apparent.
