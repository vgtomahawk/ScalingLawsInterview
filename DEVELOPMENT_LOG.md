# Development Log - Scaling Laws Interview

**Date:** April 3, 2026
**Status:** Ready for testing in main branch

---

## 🎯 Project Goal

Create a standalone 45-minute research scientist interview testing understanding of neural scaling laws through:
1. Code review of real research code
2. Running experiments on real data
3. Answering design questions

---

## 📦 Current State (Main Branch)

### Repo Structure
```
ScalingLawsInterview/
├── README.md                          # Candidate instructions
├── pyproject.toml                     # Dependencies (pip/uv compatible)
├── fit_scaling_law_interview_v1.py    # Main fitting script
├── INTERVIEW_QUESTIONS.md             # Questions to answer
├── SIMPLE_INTERVIEW_GUIDE.md          # For interviewers
├── data/                              # 10 CSV files from Mar28
│   ├── aggregated_30m_k5.csv
│   ├── aggregated_136m_k5.csv
│   ├── aggregated_233m_k5.csv
│   ├── aggregated_728m_k5.csv
│   ├── aggregated_1b_k5.csv
│   ├── aggregated_3b_k5.csv
│   └── ... (seed variants)
└── DEVELOPMENT_LOG.md                 # This file
```

### Dependencies (pyproject.toml)
```toml
dependencies = [
    "numpy>=1.26,<2.0",
    "scipy>=1.13,<2.0",
    "scikit-learn>=1.3,<2.0",
]
```

Based on py_scaling_laws environment:
- numpy 1.26.4
- scipy 1.17.1
- scikit-learn 1.8.0

Flexible version constraints for compatibility with pip/uv.

---

## 🔧 Key Technical Decisions

### 1. Data Location
**Original:** `~/Downloads/ScalingFilesMar28/`
**Now:** `./data/` (included in repo)

Script automatically checks:
1. First: `./data/` (relative to script location)
2. Fallback: `~/Downloads/ScalingFilesMar28/`

### 2. Simplified from v7
Removed from main fitting script:
- Sigma calculations (substitution ratios)
- Kappa calculations (marginal benefit)
- Plotting functions
- LODO cross-validation
- 3D retrieval fitting

**Why:** Keep interview focused on core concepts. These are mentioned in discussion questions.

### 3. Interview Format
**Chosen:** Code review + design discussion (not Jupyter notebook)

**Rationale:**
- No hosting infrastructure needed
- Tests real code reading skills
- More practical/realistic
- Works async, take-home, or live

---

## 📊 Expected Output

When candidate runs `python fit_scaling_law_interview_v1.py`:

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
openbookqa           | 5.05        | 7.07     | 37.97     | 0.9293   | 0.6203
commonsense_qa       | FAILED (convergence)
...

FITTED PARAMETERS
BENCHMARK            | A          | α        | B          | β        | L₀
--------------------------------------------------------------------------------
arc_challenge        | 67.39      | 0.1782   | 427.87     | 0.2549   | 0.0000
arc_easy             | 329.71     | 0.2859   | 103.83     | 0.1702   | 0.0000
hellaswag            | 3445.16    | 0.4712   | 11128.60   | 0.4609   | 1.4134
openbookqa           | 499.81     | 0.3168   | 95.64      | 0.1529   | 0.3690
```

**Key observations for discussion:**
- openbookqa: Large LOMO gap (0.93 → 0.62) = poor extrapolation
- hellaswag: High exponents (α=0.47, β=0.46) = different scaling
- Some benchmarks fail (normal, part of discussion!)

---

## 📝 Interview Structure (45 min)

### Part 1: Code Understanding (15 min)
Questions about:
- Execution flow
- CV vs LOMO difference
- Parameter interpretation (α, β, L₀)

### Part 2: Run & Observe (10 min)
- Install: `pip install -e .`
- Run: `python fit_scaling_law_interview_v1.py`
- Observe results

### Part 3: Design Questions (20 min)
Topics:
1. Visualization design (what plots to create?)
2. Metric selection (which metrics matter most?)
3. Accuracy transformations (-log(Q) vs alternatives)
4. 3D retrieval extension (functional form for f(R)?)
5. Benchmark unification (shared vs task-specific params?)
6. Production considerations (extrapolation risks)

---

## 🎓 Key Concepts Tested

### Technical Understanding
- **Chinchilla Law:** L(N, D) = A·N^(-α) + B·D^(-β) + L₀
- **Power law exponents:** α, β describe scaling rates
- **Cross-validation:** CV (interpolation) vs LOMO (extrapolation)
- **Irreducible loss:** L₀ represents task entropy

### Design Thinking
- How to visualize fits and gaps
- Which metrics to report
- Transformations for bounded metrics (accuracy)
- Extension strategies (retrieval, unification)

### Production ML
- Extrapolation risks at scale
- Validation strategies (LOMO, checkpoints)
- Uncertainty quantification
- Resource allocation decisions

---

## 📚 References Cited

1. **Hoffmann et al. (2022)** - Training Compute-Optimal Large Language Models (Chinchilla)
   - Established L = A·N^(-α) + B·D^(-β) + L₀

2. **D-CPT (2024)** - Data-Continual Pre-training
   - LOMO cross-validation for universality testing
   - Four properties: Stability, Prediction, Monotonicity, Local-to-Global

3. **Krajewski et al. (2025)** - Revisiting the Scaling Properties of Downstream Metrics
   - Apple ML paper on accuracy transformations
   - -log(Q) for fitting bounded metrics
   - Paper: https://arxiv.org/abs/2512.08894
   - Code: https://github.com/apple/ml-scaling-downstream-metrics

---

## 🧪 Testing Status

### Tested in py_scaling_laws environment:
- ✅ Script runs successfully
- ✅ Loads 9 benchmarks from data/
- ✅ Fits 5 benchmarks successfully
- ✅ 4 benchmarks fail (expected - discussion point)
- ✅ Takes ~30 seconds
- ✅ Output matches expected format

### Still to test:
- ⏳ Fresh install in py_scaling_law_interview environment
- ⏳ `pip install -e .` from pyproject.toml
- ⏳ Verify all dependencies install correctly
- ⏳ Test with uv (modern package manager)

---

## 🚀 Next Steps

### Immediate (Before Sharing):
1. **Test in py_scaling_law_interview environment** (user testing now)
   ```bash
   cd ScalingLawsInterview
   pip install -e .
   python fit_scaling_law_interview_v1.py
   ```

2. **Verify installation works:**
   - Dependencies install correctly
   - Script finds data/ folder
   - Output is correct

3. **Commit and push to main branch:**
   ```bash
   git add .
   git commit -m "Add complete interview package with data"
   git push origin main
   ```

### Future (After Main Stable):

4. **Create `interviewee` branch:**
   ```bash
   git checkout -b interviewee

   # Remove/hide:
   - DEVELOPMENT_LOG.md (internal)
   - SIMPLE_INTERVIEW_GUIDE.md (has answer guidance)
   - Maybe add .gitignore for answer files

   # Keep clean:
   - README.md
   - fit_scaling_law_interview_v1.py
   - INTERVIEW_QUESTIONS.md (blank answers)
   - pyproject.toml
   - data/

   git commit -m "Create clean interviewee branch"
   git push origin interviewee
   ```

5. **Share with candidates:**
   - Point them to `interviewee` branch
   - Or send zip from that branch
   - Main branch stays private with full context

---

## 🎯 Grading Rubric (Summary)

### Code Understanding (30 pts)
- Execution flow (10 pts)
- CV vs LOMO (10 pts)
- Parameter interpretation (10 pts)

### Execution & Observation (20 pts)
- Runs successfully (5 pts)
- Identifies patterns (10 pts)
- Insightful observations (5 pts)

### Design Questions (50 pts)
- Visualization design (10 pts)
- Metric selection (10 pts)
- Accuracy transformation (10 pts)
- 3D extension (10 pts)
- Production considerations (10 pts)

**Pass threshold:** 70/100

---

## 💡 Interview Advantages

**vs Jupyter Notebook:**
- ✅ No hosting infrastructure
- ✅ Tests real code reading
- ✅ More realistic workflow
- ✅ Works async/take-home/live

**vs Whiteboard:**
- ✅ Tests practical skills
- ✅ Uses real data
- ✅ More concrete

**vs LeetCode:**
- ✅ Domain-relevant (ML research)
- ✅ Tests design thinking
- ✅ Realistic research scenario

---

## 📝 Known Issues / Edge Cases

1. **Some benchmarks fail to converge:**
   - commonsense_qa: maxfev exceeded
   - sciq: convergence issues
   - **Status:** Expected, part of discussion

2. **dclm_val_ppl has negative R²:**
   - Poor fit quality
   - **Status:** Expected, shows real-world messiness

3. **lambada_standard, piqa: insufficient data:**
   - Only 1 data point
   - **Status:** Expected, filtered out automatically

**All "issues" are features for interview discussion!**

---

## 🔐 Security / Privacy Notes

- ✅ Data is aggregated benchmark results (no PII)
- ✅ Model sizes and metrics are public research
- ✅ No proprietary information exposed
- ✅ Safe to open-source

---

## 📦 Distribution Strategy

### Option 1: GitHub (Recommended)
```
Main branch: Full context (private)
Interviewee branch: Clean version (share this)
```

### Option 2: Zip File
```
Create zip from interviewee branch
Send via email/Slack
```

### Option 3: Fork
```
Candidate forks interviewee branch
Submits answers via PR
Easy to review their code
```

---

## 🎬 Final State

**Repo:** https://github.com/vgtomahawk/ScalingLawsInterview
**Status:** Main branch ready for testing
**Next:** User testing in py_scaling_law_interview environment

---

## 📞 Contact / Maintenance

**Created by:** Scaling Laws Research Team
**Date:** April 2026
**Purpose:** Research scientist technical interview
**Maintained by:** [Add maintainer info]

---

**Ready to test!** 🚀
