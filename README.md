# Neural Scaling Laws Interview

**Time:** 45 minutes
**Format:** Code review + design questions

## Overview

This interview tests your understanding of neural scaling laws through:
1. Reading research code
2. Running experiments on real data
3. Answering design questions

You'll work with the **Chinchilla scaling law**:

```
L(N, D) = A·N^(-α) + B·D^(-β) + L₀
```

Where:
- `N` = Model size (parameters)
- `D` = Training data size (tokens)
- `L` = Loss (perplexity)
- `A, α, B, β, L₀` = Parameters to fit

---

## Setup

### Requirements
- Python 3.9+
- pip or uv

### Installation

**Option 1: Using pip**
```bash
pip install -e .
```

**Option 2: Using uv** (faster)
```bash
uv pip install -e .
```

**Option 3: Manual (if above fails)**
```bash
pip install numpy scipy scikit-learn
```

---

## Interview Tasks

### Part 1: Code Understanding (15 min)

Read `fit_scaling_law_interview_v1.py` and understand:
- How data is loaded
- How the scaling law is fitted
- What CV and LOMO cross-validation do

### Part 2: Run the Code (10 min)

```bash
python fit_scaling_law_interview_v1.py
```

Observe the output:
- Which benchmarks fit well?
- What are the CV vs LOMO R² gaps?
- How do parameters vary across tasks?

### Part 3: Answer Questions (20 min)

Open `INTERVIEW_QUESTIONS.md` and answer all questions.

Topics covered:
- Code flow and implementation
- Cross-validation interpretation
- Visualization design
- Accuracy transformations
- 3D extension with retrieval
- Production considerations

---

## Files

```
.
├── README.md                          # This file
├── pyproject.toml                     # Dependencies
├── fit_scaling_law_interview_v1.py    # Main script
├── INTERVIEW_QUESTIONS.md             # Questions to answer
├── SIMPLE_INTERVIEW_GUIDE.md          # For interviewers
└── data/                              # Real benchmark data
    └── *.csv                          # Aggregated results
```

---

## Expected Output

When you run the script, you should see:

```
SCALING LAW FITTING - INTERVIEW VERSION
========================================

Loading data from: ./data
✓ Loaded 9 benchmarks

BENCHMARK            | Overall ARE | CV ARE   | LOMO ARE  | CV R²    | LOMO R²
--------------------------------------------------------------------------------
arc_challenge        | 3.33        | 3.26     | 5.61      | 0.9674   | 0.9439
arc_easy             | 5.82        | 7.54     | 16.39     | 0.9246   | 0.8361
hellaswag            | 2.14        | 1.82     | 8.95      | 0.9818   | 0.9105
...
```

Some benchmarks may fail - this is expected and part of the discussion!

---

## Submission

When complete, please provide:
1. Your answers to all questions in `INTERVIEW_QUESTIONS.md`
2. Any code you write (visualizations, extensions, etc.)
3. The output from running the script

---

## Key Concepts

- **Chinchilla Law**: Optimal scaling of model size and training data
- **Cross-Validation (CV)**: Tests interpolation quality
- **LOMO**: Leave-One-Model-Out - tests extrapolation to unseen sizes
- **Power Law Exponents**: α and β describe scaling rates
- **Irreducible Loss (L₀)**: Best possible loss (task entropy)

---

## References

1. **Hoffmann et al. (2022)** - Chinchilla paper
2. **D-CPT (2024)** - LOMO cross-validation framework
3. **Krajewski et al. (2025)** - Downstream metrics scaling
   - Paper: https://arxiv.org/abs/2512.08894
   - Code: https://github.com/apple/ml-scaling-downstream-metrics

---

**Good luck!** 🚀

*For interviewers: See `SIMPLE_INTERVIEW_GUIDE.md`*
