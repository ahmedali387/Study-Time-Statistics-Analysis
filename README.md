# Week 02 – Mathematics & Statistics for Machine Learning

## Project contents
- `main.py`: independent eight-observation study-hours task.
- `gradient_descent_comparison.py`: compares learning rates 0.01 and 0.1 and creates `loss_plot.png`.
- `study_hours_vs_quiz_marks.py`: creates `study_hours_vs_quiz_marks.png`, a scatter plot of the eight study-hour/quiz-mark pairs.
- `guided_practices.py`: reproducible calculations for Sheet 3 Guided Practices 2.1–2.8.
- `output.txt`: captured output from the scripts.
- `loss_plot.png`: generated loss-versus-iteration graph.
- `study_hours_vs_quiz_marks.png`: generated study-hours-versus-quiz-marks scatter plot.

## Walkthrough reproduction
The sibling `walkthrough/` folder contains the three runnable Sheet 3 programs:
`lesson.py`, `statistics_workshop.py`, and `learn_one_weight.py`.
They preserve the supplied inputs, formulas, iteration counts, and original learning rate.

## Requirements
- Python 3.11 is a reasonable starting point, subject to package compatibility.
- NumPy
- Matplotlib (needed only for the gradient-descent plot)

Install:
```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run from this folder:
```bash
python main.py
python gradient_descent_comparison.py
python study_hours_vs_quiz_marks.py
python guided_practices.py
```

Run the Sheet 3 walkthrough from the `walkthrough` folder:
```bash
python -m pip install numpy
python lesson.py
python statistics_workshop.py
python learn_one_weight.py
```

## Data provenance
The eight study-hour values and paired quiz marks in `main.py` are the synthetic example values supplied in the Week 02 assignment screenshot. The Sheet 3 walkthrough inputs are reproduced from the user-provided Sheet 3 text. Guided-practice inputs are copied from Sheet 3.

## Variance convention
NumPy `var()` and `std()` use population convention by default (`ddof=0`, divide by n). Sample variance and sample standard deviation use `ddof=1`, divide by n-1.

## Interpretation notes
- The outlier experiment replaces the final study-hour value 5.0 with 25.0. The mean and variance rise substantially; the median is more resistant.
- The constant vector has zero variance and zero standard deviation. Pearson correlation involving a constant variable is undefined because its standard deviation is zero; the program states this clearly rather than reporting a meaningful coefficient.
- Correlation describes linear association, not causation.
- In gradient descent, each run starts from weight zero. Loss is recorded before each update. The learning rates are compared on Sheet 3's one-weight example (`x=[1,2,3]`, `y=[2,4,6]`).

## Observation / limitation
The example dataset is synthetic and very small. It demonstrates calculations but cannot establish a general causal relationship between study time and quiz performance. The Sheet 3 noon-only sampling example likewise does not justify claims about all-day response times.
