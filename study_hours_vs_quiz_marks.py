"""Plot the relationship between study hours and quiz marks."""
import numpy as np
import matplotlib.pyplot as plt

study_hours = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0])
quiz_marks = np.array([42, 48, 55, 62, 68, 74, 81, 88])

correlation = np.corrcoef(study_hours, quiz_marks)[0, 1]

plt.figure()
plt.scatter(study_hours, quiz_marks)
plt.xlabel("Study Hours")
plt.ylabel("Quiz Marks")
plt.title(f"Study Hours vs Quiz Marks (r = {correlation:.3f})")
plt.grid(True)
plt.tight_layout()
plt.savefig("study_hours_vs_quiz_marks.png", dpi=150)
print(f"Pearson correlation: {correlation:.4f}")
print("Saved study_hours_vs_quiz_marks.png")
