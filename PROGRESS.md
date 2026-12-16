# Progress log

## Day 1: Python and NumPy refresh, Wine Chemistry by Hand ✅
- **Done:** pure-Python `mean`/`std`/`zscore`/`minmax`/`count_by` with type hints and asserts; loaded the wine data with `np.genfromtxt`; NumPy versions agree with pure Python within 1e-9; broadcast z-score of all 11 features; 5 mask questions answered; stretch task `corrcoef` from `Z.T @ Z` done.
- **Result:** NumPy was 17-27x faster on 1M elements, below the 50x target (Python 3.14 is fast, and NumPy is memory-bound at this size).
- **Weak spots to revise:** boolean masks, `axis=0` vs `axis=1`, broadcasting rules (compare shapes from the right), timing with `time.perf_counter` / `%timeit`. Claude wrote Milestones 3B-4 and the stretch task, so practise masks and broadcasting by hand.
- **Viva:** I read the model answers instead of answering. Revisit `ddof`, why `X - X.mean(axis=1)` fails, the 68-95-99.7 rule, and correlation vs causation.
- **Key findings:** features need scaling; features are skewed and heavy-tailed (8.8% of wines beyond 3 std on some feature); quality is imbalanced (82% are 5 or 6); alcohol (+0.48) and volatile acidity (-0.39) correlate most with quality.
