"""Additional Sheet 3 check: compare stable rate 0.1 with unstable rate 1.1."""

for rate in (0.1, 1.1):
    w = 3.0
    print(f"Learning rate: {rate}")
    for step in range(5):
        w -= rate * 2 * w
        print(step, round(w, 3), round(w * w, 3))
    print()
