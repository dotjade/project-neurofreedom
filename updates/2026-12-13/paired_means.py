"""Illustrative aggregate-means check; no patient data. Python 3."""
total_n, total_mean = 334, 74.2
later_n, later_mean = 35, 30.9
other_n = total_n - later_n
for paired_baseline in (60.0, 74.2, 85.0):
    other_baseline = (total_n * total_mean - later_n * paired_baseline) / other_n
    reconstructed = (later_n * paired_baseline + other_n * other_baseline) / total_n
    assert abs(reconstructed - total_mean) < 1e-10
    assert 0 <= other_baseline <= 100
    print(f"{paired_baseline:.2f}, {other_baseline:.2f}, {paired_baseline - later_mean:.2f}")
print(f"Count ratio, not retention: {later_n / total_n:.1%}")
