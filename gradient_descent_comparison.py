"""Compare the requested learning rates on Sheet 3's one-weight model."""
import numpy as np
import matplotlib.pyplot as plt

x = np.array([1., 2., 3.])
y = np.array([2., 4., 6.])
rates = [0.01, 0.1]
iterations = 50
histories = {}

for rate in rates:
    w = 0.0  # Reset starting coefficient for each independent run.
    losses = []
    for step in range(iterations):
        residual = w * x - y
        loss = np.mean(residual ** 2)
        gradient = 2 * np.mean(x * residual)
        losses.append(loss)
        w -= rate * gradient
    histories[rate] = losses
    print(f"Learning rate {rate}: final weight={w:.6f}, final recorded loss={losses[-1]:.8f}")

plt.figure()
for rate, losses in histories.items():
    plt.plot(range(iterations), losses, label=f"Learning rate {rate}")
plt.xlabel("Iteration")
plt.ylabel("Mean squared error loss")
plt.title("Gradient descent: loss versus iteration")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("loss_plot.png", dpi=150)
print("Saved loss_plot.png")
