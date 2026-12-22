"""Independent Week 02 study-time statistics task."""
import numpy as np

study_hours = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0])
quiz_marks = np.array([42, 48, 55, 62, 68, 74, 81, 88])

print("STUDY-TIME DATA")
print("Study hours:", study_hours.tolist())
print("Quiz marks:", quiz_marks.tolist())
print("\nDESCRIPTIVE STATISTICS")
print("Mean:", study_hours.mean())
print("Median:", np.median(study_hours))
print("Population variance:", study_hours.var(ddof=0))
print("Sample variance:", study_hours.var(ddof=1))
print("Population standard deviation:", study_hours.std(ddof=0))
print("Sample standard deviation:", study_hours.std(ddof=1))

v1 = np.array([2, 3], dtype=float)
v2 = np.array([4, 5], dtype=float)
print("\nDOT PRODUCT")
print("Vectors:", v1.tolist(), v2.tolist())
print("Dot product:", np.dot(v1, v2))
print("Dot product of study hours and quiz marks:", np.dot(study_hours, quiz_marks))

print("\nPAIRED DATA RELATIONSHIP")
print("Population covariance:", np.cov(study_hours, quiz_marks, ddof=0)[0, 1])
print("Pearson correlation:", np.corrcoef(study_hours, quiz_marks)[0, 1])

print("\nOUTLIER EXPERIMENT")
with_outlier = study_hours.copy()
with_outlier[-1] = 25.0
print("Original mean and median:", study_hours.mean(), np.median(study_hours))
print("With-outlier data:", with_outlier.tolist())
print("Outlier mean:", with_outlier.mean())
print("Outlier median:", np.median(with_outlier))
print("Original population variance:", study_hours.var(ddof=0))
print("Outlier population variance:", with_outlier.var(ddof=0))

print("\nCONSTANT VECTOR EXPERIMENT")
constant_data = np.array([5, 5, 5, 5, 5, 5, 5, 5], dtype=float)
print("Constant data:", constant_data.tolist())
print("Mean:", constant_data.mean())
print("Population variance:", constant_data.var(ddof=0))
print("Population standard deviation:", constant_data.std(ddof=0))
print("Correlation with a constant vector is undefined (zero standard deviation).")
