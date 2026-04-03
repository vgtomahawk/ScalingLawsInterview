# Scaling Laws Interview Questions
## Time: 45 minutes

---

## Part 1: Code Understanding (15 minutes)

Please review `fit_scaling_law_interview_v1.py` and answer:

### Q1.1: Code Flow
Walk through the execution flow when `main()` is called. What are the key steps?

**YOUR ANSWER:**
```
[Write your answer here]
```

---

### Q1.2: Cross-Validation Methods
The code implements two CV methods: `run_with_cv()` and `run_with_lomo_cv()`.

**a)** What is the key difference between them?

**YOUR ANSWER:**
```
[Write your answer here]
```

**b)** Why do we need both? What does each measure?

**YOUR ANSWER:**
```
[Write your answer here]
```

---

### Q1.3: Parameter Interpretation
After running the code, you'll see fitted parameters like:
```
arc_challenge | A=0.7181 | α=0.3098 | B=1.9254 | β=0.2733 | L₀=1.1133
```

**a)** What does α ≈ 0.31 tell us about how loss scales with model size?

**YOUR ANSWER:**
```
[Write your answer here]
```

**b)** What does β ≈ 0.27 tell us about how loss scales with data size?

**YOUR ANSWER:**
```
[Write your answer here]
```

**c)** What does L₀ represent conceptually?

**YOUR ANSWER:**
```
[Write your answer here]
```

---

## Part 2: Run the Code (10 minutes)

### Q2.1: Execute and Observe

Run the script:
```bash
cd /Users/vgangal/MRCStan/scaling-laws/scaling_law_scripts/interview
python fit_scaling_law_interview_v1.py
```

**a)** Which benchmark has the best fit quality (highest CV R²)?

**YOUR ANSWER:**
```
Benchmark: _______________
CV R²: _______________
```

**b)** Which benchmark has the largest gap between CV R² and LOMO R²?

**YOUR ANSWER:**
```
Benchmark: _______________
Gap (CV R² - LOMO R²): _______________

What does this large gap indicate?
[Your interpretation]
```

**c)** Compare the exponents (α, β) across different benchmarks. Do they vary significantly?

**YOUR ANSWER:**
```
[Your observations]
```

---

## Part 3: Design Questions (20 minutes)

### Q3.1: Visualization Design

The current code has no plotting. Design visualizations to help understand the results.

**a)** Sketch or describe 2-3 plots you would create to visualize:
- The quality of the fit
- How well the law extrapolates
- Differences across benchmarks

**YOUR ANSWER:**
```
Plot 1:
[Description]

Plot 2:
[Description]

Plot 3 (optional):
[Description]
```

**b)** For each plot, what insight would it provide?

**YOUR ANSWER:**
```
[Your answer]
```

---

### Q3.2: Metrics and Evaluation

The code reports several metrics: Overall ARE, CV ARE, LOMO ARE, CV R², LOMO R².

**a)** If you could only report TWO metrics to summarize fit quality, which would you choose and why?

**YOUR ANSWER:**
```
Metric 1: _______________
Why: [Your reasoning]

Metric 2: _______________
Why: [Your reasoning]
```

**b)** What threshold would you use to decide if a scaling law is "production-ready" for predicting performance of larger models?

**YOUR ANSWER:**
```
[Your answer - consider both fit quality and extrapolation]
```

---

### Q3.3: Extension to Accuracy Metrics

Currently, the code fits perplexity. How would you extend it for accuracy metrics?

**a)** The code has this transformation for accuracy:
```python
if 'acc' in target_metric:
    y_val = 1.0 - y_val  # Convert to error rate
```

Is this sufficient? Or would you apply additional transformations?
(Hint: Consider the Krajewski et al. 2025 paper discussed earlier)

**YOUR ANSWER:**
```
[Your answer]
```

**b)** Sketch the modified code or describe the changes needed.

**YOUR ANSWER:**
```python
# Pseudocode or actual code
```

---

### Q3.4: Retrieval Extension (3D Scaling Law)

The full research project extends this to include retrieval:
```
L(N, D, R) = A·N^(-α) + B·D^(-β) + f(R) + L₀
```

**a)** Propose a functional form for `f(R)`. Should it be:
- Power law: `C·R^(-γ)`
- Logarithmic: `C·log(1 + R/R₀)`
- Hill equation: `C·R^n / (K^n + R^n)`
- Something else?

**YOUR ANSWER:**
```
Proposed form: _______________

Reasoning:
[Your answer]
```

**b)** How would you modify the code to fit this 3D law? Describe the key changes needed.

**YOUR ANSWER:**
```
[Your design approach]
```

**c)** What challenge might arise from fitting all 7+ parameters simultaneously?
(Hint: Think about "explanatory leakage")

**YOUR ANSWER:**
```
[Your answer]
```

---

### Q3.5: Production Considerations

Suppose you need to deploy this scaling law to predict the loss of a 70B parameter model trained on 1.4T tokens.

**a)** What data would you want to validate the extrapolation quality before trusting the prediction?

**YOUR ANSWER:**
```
[Your answer]
```

**b)** What are the main risks of using this extrapolation for resource allocation decisions?

**YOUR ANSWER:**
```
[Your answer]
```

**c)** How would you communicate uncertainty in your predictions?

**YOUR ANSWER:**
```
[Your answer]
```

---

### Q3.6: Benchmark Unification

You observed that different benchmarks have different (α, β) parameters.

**a)** Propose a strategy to create a "unified" scaling law that works across multiple benchmarks.

**YOUR ANSWER:**
```
[Your approach]
```

**b)** What would you share across tasks vs. make task-specific?

**YOUR ANSWER:**
```
Shared parameters:
[Your answer]

Task-specific parameters:
[Your answer]

Reasoning:
[Your answer]
```

---

## Bonus Question (If time permits)

### Q4: LODO Cross-Validation

The code comment mentions LODO (Leave-One-Data-size-Out) as another CV method.

**a)** How would LODO differ from LOMO? What would it test?

**YOUR ANSWER:**
```
[Your answer]
```

**b)** Sketch the implementation:

**YOUR ANSWER:**
```python
def run_with_lodo_cv(N, D, L, p0, bounds):
    """Leave-One-Data-size-Out CV."""
    # Your implementation sketch
    pass
```

---

## Submission

When complete, please share:
1. Your answers to all questions above
2. Any code you wrote (plots, transformations, extensions)
3. The output from running the script

---

## Grading Rubric (Internal - Not for Candidate)

### Code Understanding (30 points)
- [ ] Correctly explains execution flow (10 pts)
- [ ] Understands CV vs LOMO difference (10 pts)
- [ ] Can interpret fitted parameters (10 pts)

### Execution & Observation (20 points)
- [ ] Successfully runs code (5 pts)
- [ ] Identifies key patterns in results (10 pts)
- [ ] Makes insightful observations (5 pts)

### Design Questions (50 points)
- [ ] Visualization design is thoughtful (10 pts)
- [ ] Metrics selection is justified (10 pts)
- [ ] Accuracy transformation approach is sound (10 pts)
- [ ] 3D extension proposal is reasonable (10 pts)
- [ ] Production considerations are practical (10 pts)

**Total: 100 points**

**Pass threshold: 70 points**

---

## Key Indicators

**Strong Performance:**
- Understands extrapolation vs interpolation
- Proposes saturation-based retrieval function
- Identifies explanatory leakage risk
- Suggests log-transform for accuracy
- Thinks about uncertainty quantification

**Red Flags:**
- Can't explain CV vs LOMO difference
- No consideration of extrapolation risks
- Proposes overly complex solutions without justification
- Doesn't understand parameter interpretation
