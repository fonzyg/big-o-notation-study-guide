# 📊 Big O Notation Study Guide

A comprehensive visual guide to understanding algorithm complexity and Big O notation for data structures and algorithms.

![Big O Comparison](big_o_comparison.png)

## 🎯 Overview

This repository contains educational materials to help you master Big O notation and algorithm complexity analysis. It includes:

- **Visual diagrams** comparing different time complexities
- **Working code examples** for each complexity type
- **Interactive HTML guide** with detailed explanations
- **Python implementations** of common algorithms

## 📚 Contents

### Files

- `big_o_study_guide.html` - Interactive web-based study guide
- `big_o_visualizations.py` - Python script with algorithm examples
- `big_o_comparison.png` - Visual comparison of complexity curves
- `big_o_rankings.png` - Performance ranking chart

## 🚀 Quick Start

### View the Interactive Guide

Simply open `big_o_study_guide.html` in your web browser:

```bash
open big_o_study_guide.html
```

### Run the Python Examples

```bash
python3 big_o_visualizations.py
```

This will:
- Display algorithm examples for each complexity
- Show execution with sample data
- Generate visual diagrams

## 📈 Complexity Types Covered

### Excellent Performance ⭐⭐⭐⭐⭐
- **O(1)** - Constant Time
  - Array access, hash table lookup
  - Example: `arr[index]`

- **O(log n)** - Logarithmic Time
  - Binary search, balanced trees
  - Example: Binary search on sorted array

### Good Performance ⭐⭐⭐⭐
- **O(n)** - Linear Time
  - Array traversal, linear search
  - Example: Finding maximum element

- **O(n log n)** - Linearithmic Time
  - Merge sort, quick sort, heap sort
  - Example: Efficient sorting algorithms

### Fair Performance ⭐⭐⭐
- **O(n²)** - Quadratic Time
  - Nested loops, bubble sort
  - Example: Selection sort

### Poor Performance ⭐⭐
- **O(n³)** - Cubic Time
  - Triple nested loops
  - Example: Matrix multiplication

### Terrible Performance ⭐
- **O(2ⁿ)** - Exponential Time
  - Recursive fibonacci, power sets
  - Example: Generating all subsets

- **O(n!)** - Factorial Time
  - Permutations, traveling salesman (brute force)
  - Example: All possible orderings

## 💻 Code Examples

### O(1) - Constant Time
```python
def get_element(arr, index):
    return arr[index]  # Always takes same time
```

### O(log n) - Logarithmic Time
```python
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

### O(n) - Linear Time
```python
def find_max(arr):
    max_val = arr[0]
    for num in arr:
        if num > max_val:
            max_val = num
    return max_val
```

### O(n log n) - Linearithmic Time
```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)
```

### O(n²) - Quadratic Time
```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
```

## 🎓 Key Principles

1. **Drop Constants**: O(2n) → O(n)
2. **Drop Non-Dominant Terms**: O(n² + n) → O(n²)
3. **Different Inputs = Different Variables**: O(a + b) or O(a × b)
4. **Focus on Worst-Case**: Unless specified otherwise
5. **Space Complexity Matters**: Consider both time AND space

## 📊 Complexity Comparison

| Notation | Name | n=10 | n=100 | n=1000 | Performance |
|----------|------|------|-------|--------|-------------|
| O(1) | Constant | 1 | 1 | 1 | ⭐⭐⭐⭐⭐ |
| O(log n) | Logarithmic | 3 | 7 | 10 | ⭐⭐⭐⭐⭐ |
| O(n) | Linear | 10 | 100 | 1,000 | ⭐⭐⭐⭐ |
| O(n log n) | Linearithmic | 30 | 700 | 10,000 | ⭐⭐⭐⭐ |
| O(n²) | Quadratic | 100 | 10,000 | 1,000,000 | ⭐⭐⭐ |
| O(n³) | Cubic | 1,000 | 1,000,000 | 1B | ⭐⭐ |
| O(2ⁿ) | Exponential | 1,024 | 1.27×10³⁰ | ∞ | ⭐ |
| O(n!) | Factorial | 3,628,800 | ∞ | ∞ | ☠️ |

## 🛠️ Requirements

- Python 3.6+
- matplotlib (for generating visualizations)
- numpy (for numerical computations)

### Installation

```bash
pip install matplotlib numpy
```

## 📖 Usage

### Generate Visualizations

```bash
python3 big_o_visualizations.py
```

This will create:
- `big_o_comparison.png` - Complexity growth curves
- `big_o_rankings.png` - Performance rankings chart

### View Interactive Guide

Open `big_o_study_guide.html` in any modern web browser for an interactive learning experience with:
- Color-coded complexity cards
- Code examples with syntax highlighting
- Visual diagrams
- Comparison tables
- Quick reference guide

## 🤝 Contributing

Feel free to contribute by:
- Adding more algorithm examples
- Improving visualizations
- Fixing bugs or typos
- Suggesting new features

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

Created as a study guide for understanding algorithm complexity and Big O notation in computer science.

## 📚 Resources

- [Big O Cheat Sheet](https://www.bigocheatsheet.com/)
- [Introduction to Algorithms (CLRS)](https://mitpress.mit.edu/books/introduction-algorithms-third-edition)
- [Algorithm Complexity Analysis](https://www.geeksforgeeks.org/analysis-of-algorithms-set-1-asymptotic-analysis/)

---

⭐ If you find this helpful, please consider giving it a star!

**Happy Learning! 🚀**
