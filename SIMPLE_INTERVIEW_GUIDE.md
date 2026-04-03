# Simple Interview Format - Guide

## ✅ What This Is

A **code review + design discussion** interview using real research code.

**More practical than notebook:** Tests ability to understand existing code and propose improvements.

---

## 📦 What You Give Candidate

1. **Clone this repo** or send them a zip with:
   - `fit_scaling_law_interview_v1.py` (script)
   - `INTERVIEW_QUESTIONS.md` (questions)
   - `data/` folder (benchmark CSVs included!)
   - `pyproject.toml` (dependencies)

That's it! No complex setup, no hosting needed. Data is included in the repo.

---

## ⏱️ Interview Format (45 minutes)

### Part 1: Code Understanding (15 min)
Candidate reads the script and answers questions about:
- Execution flow
- CV vs LOMO difference
- Parameter interpretation

### Part 2: Run & Observe (10 min)
Candidate runs:
```bash
python fit_scaling_law_interview_v1.py
```

They observe:
- Which benchmarks fit well
- CV vs LOMO gaps
- Parameter variations

### Part 3: Design Questions (20 min)
Candidate proposes:
- Visualization approaches
- Metric selection
- Accuracy transformation
- 3D retrieval extension
- Production considerations

---

## 🎯 How to Conduct

### Before Interview:
```bash
# 1. Test the script works
cd ScalingLawsInterview
pip install -e .  # or: uv pip install -e .
python fit_scaling_law_interview_v1.py

# 2. Share repo with candidate
# Option A: Give them the GitHub repo URL
# Option B: Send them a zip of the repo
# Everything (code + data) is already included!
```

### During Interview:

**Option A: Screen Share**
```
1. Candidate shares screen
2. They open fit_scaling_law_interview_v1.py
3. Walk through code together (5 min)
4. They run it, observe output (5 min)
5. They answer questions in INTERVIEW_QUESTIONS.md (35 min)
```

**Option B: Take-Home**
```
1. Send them the files
2. Give 45 min time limit
3. They submit answers + any code they write
4. Follow-up discussion call (15 min)
```

**Option C: Hybrid**
```
1. Send files 1 day before
2. "Review the code, but don't run it yet"
3. During interview: they run it and answer questions live
```

---

## 📊 Expected Output

When they run the script, they should see:

```
================================================================================
SCALING LAW FITTING - INTERVIEW VERSION
================================================================================

Fitting: L(N, D) = A·N^(-α) + B·D^(-β) + L₀

Loading data from: /Users/vgangal/Downloads/ScalingFilesMar28
✓ Loaded 7 benchmarks

================================================================================
BENCHMARK            | Overall ARE | CV ARE   | LOMO ARE  | CV R²    | LOMO R²
--------------------------------------------------------------------------------
arc_challenge        | 3.43        | 2.91     | 3.88      | 0.9708   | 0.9612
arc_easy             | 4.95        | 5.03     | 6.63      | 0.9410   | 0.9121
commonsense_qa       | 5.68        | 5.77     | 7.54      | 0.6775   | 0.5748
hellaswag            | 2.33        | 2.35     | 2.74      | 0.9861   | 0.9847
openbookqa           | 4.42        | 4.44     | 5.23      | 0.9365   | 0.9262
sciq                 | 9.76        | 10.08    | 12.60     | 0.8742   | 0.8230
================================================================================

================================================================================
FITTED PARAMETERS
================================================================================
BENCHMARK            | A          | α        | B          | β        | L₀
--------------------------------------------------------------------------------
arc_challenge        | 0.7181     | 0.3098   | 1.9254     | 0.2733   | 1.1133
arc_easy             | 0.4877     | 0.3761   | 2.3659     | 0.2176   | 1.0299
commonsense_qa       | 1.0848     | 0.1564   | 2.9084     | 0.0869   | 2.1619
hellaswag            | 0.1889     | 0.4712   | 0.7762     | 0.4609   | 1.4134
openbookqa           | 0.4229     | 0.4073   | 2.6954     | 0.2074   | 1.6579
sciq                 | 0.3291     | 0.5529   | 3.7844     | 0.2587   | 0.9522
================================================================================

✓ Fitting complete!
```

---

## 🎯 What You're Testing

### Technical Skills (40%)
- Can read and understand research code
- Understands statistical concepts (CV, extrapolation)
- Can interpret fitted parameters

### Design Thinking (40%)
- Proposes sensible visualizations
- Thinks about production risks
- Understands tradeoffs

### ML Knowledge (20%)
- Knows about scaling laws literature
- Understands transformations (log-accuracy)
- Recognizes common pitfalls

---

## ✅ Strong Candidate Answers

**Q: Difference between CV and LOMO?**
> "CV tests interpolation - how well we fit within the data distribution. LOMO tests extrapolation - can we predict unseen model sizes? The gap between them indicates whether the scaling law is universal."

**Q: What functional form for retrieval f(R)?**
> "Logarithmic like -C·log(1 + R/R₀) because retrieval exhibits saturation - first tokens help most, then diminishing returns. Power law doesn't saturate naturally."

**Q: Production risks for 70B prediction?**
> "Main risk is that scaling behavior changes at larger scales (breakdown of power law). Would want intermediate checkpoints (e.g., 10B, 30B) to validate extrapolation before committing to full 70B run."

---

## ❌ Red Flags

- Can't explain CV vs LOMO after reading code
- Proposes complex solutions without justifying why
- No mention of extrapolation uncertainty
- Doesn't understand what α and β represent
- Can't connect to literature (Chinchilla, D-CPT)

---

## 📝 Grading

Use `INTERVIEW_QUESTIONS.md` for detailed rubric.

**Quick assessment:**
- **Excellent (85+):** Understands deeply, proposes thoughtful designs
- **Good (70-84):** Solid understanding, reasonable proposals
- **Pass (60-69):** Basic understanding, some gaps
- **Fail (<60):** Doesn't understand core concepts

---

## 🚀 Advantages of This Format

**vs. Jupyter Notebook:**
- ✅ No hosting needed
- ✅ No environment setup for candidate
- ✅ Tests real-world code reading
- ✅ More like actual research work

**vs. Whiteboard:**
- ✅ Tests practical coding skills
- ✅ Uses real data
- ✅ More concrete discussions

**vs. LeetCode:**
- ✅ Domain-relevant (ML research)
- ✅ Tests design thinking, not just algorithms
- ✅ More realistic

---

## 📦 Candidate Package (What to Send)

**Option 1: Share GitHub Repo**
```
Send them: https://github.com/YOUR_USERNAME/ScalingLawsInterview

Instructions:
1. Clone the repo
2. pip install -e .
3. python fit_scaling_law_interview_v1.py
```

**Option 2: Send Zip File**
```
ScalingLawsInterview/
├── fit_scaling_law_interview_v1.py    # The script
├── INTERVIEW_QUESTIONS.md             # Questions to answer
├── pyproject.toml                     # Dependencies
├── README.md                          # Full instructions
└── data/                              # Benchmark data (included!)
    └── *.csv
```

Candidate just needs to:
1. Unzip
2. `pip install -e .`
3. `python fit_scaling_law_interview_v1.py`

Everything is self-contained!

---

## 🎬 Ready to Use!

This format requires **zero infrastructure** - just send files and let them work.

Perfect for:
- Remote interviews
- Asynchronous screening
- Practical code review skills
- Real research scenarios

The script is self-contained and tests exactly what matters for your team! 🚀
