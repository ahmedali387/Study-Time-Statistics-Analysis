"""Reproducible calculations for Sheet 3 Guided Practices 2.1-2.8."""
import numpy as np

print("2.1 Weighted score")
x = np.array([2, 5, 1])
weights = np.array([3, 0.5, -2])
print("Original:", np.dot(x, weights) + 4)
x_changed = np.array([2, 5, 3])
print("Third feature changed to 3:", np.dot(x_changed, weights) + 4)

print("\n2.2 Matrix product")
A = np.array([[1, 2], [0, 3]])
B = np.array([[4, 1], [2, 5]])
print("AB:\n", A @ B)
print("BA:\n", B @ A)

print("\n2.3 Conditional probability")
print("P(mobile and failed) =", 8 / 80)
print("P(failed given mobile) =", 8 / 20)
print("After 12 additional mobile successes =", 8 / 32)

print("\n2.4 Sampling and inference")
times = np.array([100, 110, 120, 130, 140])
print("Measured-sample mean (ms):", times.mean())
print("After adding 300 ms:", np.append(times, 300).mean())
print("Interpretation: noon-only sample does not establish all-day latency.")

print("\n2.5 Spread by hand")
values = np.array([3, 3, 9, 9], dtype=float)
print("Mean:", values.mean())
print("Population variance:", values.var(ddof=0))
print("Sample variance:", values.var(ddof=1))
print("Population standard deviation:", values.std(ddof=0))
shifted = values + 10
print("After adding 10: mean =", shifted.mean(), "population variance =", shifted.var(ddof=0))

print("\n2.6 Nonlinear association")
x = np.array([-2, -1, 0, 1, 2], dtype=float)
y = x ** 2
print("Correlation for y=x^2:", np.corrcoef(x, y)[0, 1])
print("Correlation for y=3x:", np.corrcoef(x, 3*x)[0, 1])

print("\n2.7 Approximate derivative")
f = lambda w: w ** 3
print("Finite difference h=0.01:", (f(2.01) - f(2)) / 0.01)
print("Exact derivative at 2:", 3 * 2 ** 2)
print("Finite difference h=0.1:", (f(2.1) - f(2)) / 0.1)

print("\n2.8 Track loss across updates")
w = 8.0
rate = 0.25
for step in range(3):
    w -= rate * 2 * w
    print("After update", step + 1, "w =", w, "loss =", w*w)
w = 8.0
for step in range(3):
    w -= 1.0 * 2 * w
    print("Rate 1.0, update", step + 1, "w =", w, "loss =", w*w)
