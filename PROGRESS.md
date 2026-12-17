# Progress log

## Day 1: Python and NumPy refresh, Wine Chemistry by Hand ✅
- **Done:** pure-Python `mean`/`std`/`zscore`/`minmax`/`count_by` with type hints and asserts; loaded the wine data with `np.genfromtxt`; NumPy versions agree with pure Python within 1e-9; broadcast z-score of all 11 features; 5 mask questions answered; stretch task `corrcoef` from `Z.T @ Z` done.
- **Result:** NumPy was 17-27x faster on 1M elements, below the 50x target (Python 3.14 is fast, and NumPy is memory-bound at this size).
- **Weak spots to revise:** boolean masks, `axis=0` vs `axis=1`, broadcasting rules (compare shapes from the right), timing with `time.perf_counter` / `%timeit`. Claude wrote Milestones 3B-4 and the stretch task, so practise masks and broadcasting by hand.
- **Viva:** I read the model answers instead of answering. Revisit `ddof`, why `X - X.mean(axis=1)` fails, the 68-95-99.7 rule, and correlation vs causation.
- **Key findings:** features need scaling; features are skewed and heavy-tailed (8.8% of wines beyond 3 std on some feature); quality is imbalanced (82% are 5 or 6); alcohol (+0.48) and volatile acidity (-0.39) correlate most with quality.

## Day 2: pandas fundamentals, Washington DC Bike Rentals ✅ (with heavy help)
- **Done:** I wrote `load_bikes` (parse_dates, `.map` labels, category dtype) and (a). Claude wrote (b)-(e), the hourly-to-daily merge check (731 rows, 0 mismatches), `bikes.py`, the 2 method chains and the commuting sentence.
- **Key findings:** the Readme's season codes are wrong (code 1 = winter, Dec-Mar); 2012 rentals were about 65% higher than 2011; working days peak at 8am and 5-6pm (commuters), weekends peak around 1pm; the casual share is 13% in winter vs 22% in spring; `hum = 0` on 2011-03-10 is a missing reading; the 165 missing hours are zero-rental hours.
- **Viva: 0/5.** Revise: why the category dtype is used, `how="left"` vs `inner` for merge checks, why missing rows can mean zero counts, checking docs against data, median vs mean for skewed data.
- **Before Day 3:** rewrite `load_bikes`, (a), (e) and Milestone 3 from a blank notebook without looking. Consider splitting labs over 2 days instead of asking for solutions. Stretch task done by Claude: 165 missing hours on 76 dates; mostly 2-5am zero-rental hours, but big gaps on 2012-10-29/30 (Hurricane Sandy) and 2011-01-26/27 (snowstorm) are closures, so "missing = zero" is only mostly true.
