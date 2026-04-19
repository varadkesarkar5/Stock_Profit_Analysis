# 📈 Stock Data Analysis — Mini Project
### Design & Analysis of Algorithms | Divide & Conquer vs Dynamic Programming

---

## 📁 Project Structure

```
stock_project/
├── backend/
│   ├── algorithms.py     ← Python: Both algorithms with comments
│   └── app.py            ← Flask web server (optional)
├── frontend/
│   └── index.html        ← Complete UI (works standalone too!)
└── README.md
```

---

## 🎯 Problem Statement

Given daily stock prices, find the **best day to BUY** and **best day to SELL**
(buy must come before sell) to earn **maximum profit**.

**Example:**
- Input:  `[100, 113, 110, 85, 105, 102, 86, 120]`
- Output: Buy Day 4 (₹85), Sell Day 8 (₹120), Profit = **₹35**

---

## 🚀 Quick Start (Two Options)

### Option A — Standalone HTML (No Installation)
1. Open `frontend/index.html` directly in your browser
2. The page runs the algorithms in JavaScript automatically
3. No Python or Flask needed!

### Option B — Python + Flask Backend
```bash
# Step 1: Install Flask
pip install flask

# Step 2: Run the server
cd backend
python app.py

# Step 3: Open in browser
# http://localhost:5000
```

---

## 🧠 Algorithms Implemented

### 1. Divide & Conquer — `O(n log n)`
- Splits the price array at the midpoint
- Recursively finds profit in LEFT and RIGHT halves
- Calculates CROSS profit (buy left, sell right)
- Returns maximum of all three

```
T(n) = 2T(n/2) + O(n)  →  O(n log n)  [by Master Theorem]
```

### 2. Dynamic Programming — `O(n)`
- Tracks minimum price seen so far (best buy opportunity)
- At each day: checks if selling today beats the current best profit
- Single pass → most efficient approach

```
One linear scan → O(n)  |  Only 3 variables → O(1) space
```

---

## 📊 Sample Output

| Criterion         | Divide & Conquer  | Dynamic Programming |
|-------------------|:-----------------:|:-------------------:|
| Time Complexity   | O(n log n)        | **O(n)** ← Better   |
| Space Complexity  | O(log n)          | **O(1)** ← Better   |
| Max Profit        | ₹35               | ₹35                 |
| Buy Day           | Day 4 @ ₹85       | Day 4 @ ₹85         |
| Sell Day          | Day 8 @ ₹120      | Day 8 @ ₹120        |
| Both Correct?     | ✓ YES             | ✓ YES               |

---

## 🎓 Presentation Tips

1. **Start** with the problem statement on the UI
2. **Run** the Sample Dataset preset first to show expected output
3. **Explain** Divide & Conquer: "We split, recurse, and combine"
4. **Explain** Dynamic Programming: "One pass, track minimum, check profit"
5. **Show** the Comparison Table — highlight O(n) vs O(n log n)
6. **Run** the Bear Market preset (decreasing prices) — profit = 0, both algorithms handle it
7. **Show** the Step-by-Step Trace table for DP explanation

---

## 📝 Files to Submit

- `backend/algorithms.py` — Main algorithm code (well-commented)
- `backend/app.py` — Flask integration
- `frontend/index.html` — Complete UI with visualization
- `README.md` — This file

---

*Mini Project · Design & Analysis of Algorithms · Python 3 · Flask · Chart.js*
