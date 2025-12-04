"""
Big O Notation - Visual Diagrams and Algorithm Examples
Study Guide for Data Structures & Algorithms
"""

import matplotlib.pyplot as plt
import numpy as np

# Create visualizations for different Big O complexities
def plot_big_o_comparison():
    """Plot comparison of different Big O complexities"""
    n = np.linspace(1, 100, 100)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Plot 1: Common complexities
    ax1.plot(n, np.ones_like(n), label='O(1) - Constant', linewidth=2)
    ax1.plot(n, np.log2(n), label='O(log n) - Logarithmic', linewidth=2)
    ax1.plot(n, n, label='O(n) - Linear', linewidth=2)
    ax1.plot(n, n * np.log2(n), label='O(n log n) - Linearithmic', linewidth=2)
    ax1.plot(n, n**2, label='O(n²) - Quadratic', linewidth=2)
    
    ax1.set_xlabel('Input Size (n)', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Operations', fontsize=12, fontweight='bold')
    ax1.set_title('Big O Complexity Comparison', fontsize=14, fontweight='bold')
    ax1.legend(loc='upper left', fontsize=10)
    ax1.grid(True, alpha=0.3)
    ax1.set_xlim([0, 100])
    ax1.set_ylim([0, 1000])
    
    # Plot 2: Focused view on efficient algorithms
    n_small = np.linspace(1, 50, 50)
    ax2.plot(n_small, np.ones_like(n_small), label='O(1) - Constant', linewidth=2, marker='o', markersize=3)
    ax2.plot(n_small, np.log2(n_small), label='O(log n) - Logarithmic', linewidth=2, marker='s', markersize=3)
    ax2.plot(n_small, n_small, label='O(n) - Linear', linewidth=2, marker='^', markersize=3)
    ax2.plot(n_small, n_small * np.log2(n_small), label='O(n log n) - Linearithmic', linewidth=2, marker='d', markersize=3)
    
    ax2.set_xlabel('Input Size (n)', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Operations', fontsize=12, fontweight='bold')
    ax2.set_title('Efficient Algorithm Complexities (Focused View)', fontsize=14, fontweight='bold')
    ax2.legend(loc='upper left', fontsize=10)
    ax2.grid(True, alpha=0.3)
    ax2.set_xlim([0, 50])
    ax2.set_ylim([0, 300])
    
    plt.tight_layout()
    plt.savefig('/Users/alfonso.avila/Downloads/big_o_comparison.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: big_o_comparison.png")
    plt.close()

def plot_complexity_chart():
    """Create a complexity ranking chart"""
    fig, ax = plt.subplots(figsize=(14, 8))
    
    complexities = [
        'O(1)\nConstant',
        'O(log n)\nLogarithmic',
        'O(n)\nLinear',
        'O(n log n)\nLinearithmic',
        'O(n²)\nQuadratic',
        'O(n³)\nCubic',
        'O(2ⁿ)\nExponential',
        'O(n!)\nFactorial'
    ]
    
    colors = ['#2ecc71', '#27ae60', '#3498db', '#f39c12', '#e67e22', '#e74c3c', '#c0392b', '#8b0000']
    performance = ['Excellent', 'Good', 'Fair', 'Bad', 'Horrible', 'Horrible', 'Horrible', 'Horrible']
    
    y_pos = np.arange(len(complexities))
    
    bars = ax.barh(y_pos, range(len(complexities), 0, -1), color=colors, alpha=0.8, edgecolor='black', linewidth=2)
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(complexities, fontsize=11, fontweight='bold')
    ax.set_xlabel('Performance (Lower is Better)', fontsize=12, fontweight='bold')
    ax.set_title('Big O Complexity Rankings\n(From Best to Worst)', fontsize=16, fontweight='bold', pad=20)
    ax.invert_yaxis()
    ax.set_xticks([])
    
    # Add performance labels
    for i, (bar, perf) in enumerate(zip(bars, performance)):
        width = bar.get_width()
        ax.text(width + 0.1, bar.get_y() + bar.get_height()/2, 
                f'{perf}', ha='left', va='center', fontsize=10, fontweight='bold')
    
    ax.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    plt.savefig('/Users/alfonso.avila/Downloads/big_o_rankings.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: big_o_rankings.png")
    plt.close()


# ============================================================================
# ALGORITHM EXAMPLES FOR EACH BIG O COMPLEXITY
# ============================================================================

print("\n" + "="*80)
print("BIG O NOTATION - ALGORITHM EXAMPLES")
print("="*80)

# ============================================================================
print("\n1. O(1) - CONSTANT TIME")
print("-" * 80)
print("Description: Execution time is constant regardless of input size")
print("Examples: Array access, hash table lookup, basic operations")
print("-" * 80)

def constant_time_example(arr, index):
    """O(1) - Accessing an element by index"""
    if index < len(arr):
        return arr[index]
    return None

def hash_lookup(hash_map, key):
    """O(1) - Hash table/dictionary lookup"""
    return hash_map.get(key)

def stack_operations():
    """O(1) - Stack push/pop operations"""
    stack = []
    stack.append(5)  # O(1) push
    stack.pop()       # O(1) pop
    return stack

print("""
Code Example:
    def get_first_element(arr):
        return arr[0]  # Always takes the same time
    
    def insert_hash(hash_map, key, value):
        hash_map[key] = value  # Constant time insertion
""")

# ============================================================================
print("\n2. O(log n) - LOGARITHMIC TIME")
print("-" * 80)
print("Description: Time grows logarithmically with input size")
print("Examples: Binary search, balanced tree operations, divide-and-conquer")
print("-" * 80)

def binary_search(arr, target):
    """O(log n) - Binary search on sorted array"""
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

def find_power_of_two(n):
    """O(log n) - Finding highest power of 2 less than n"""
    power = 0
    while (2 ** power) < n:
        power += 1
    return power - 1

print("""
Code Example:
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
    
    # Halves the search space each iteration
""")

# ============================================================================
print("\n3. O(n) - LINEAR TIME")
print("-" * 80)
print("Description: Time grows linearly with input size")
print("Examples: Array traversal, linear search, simple loops")
print("-" * 80)

def linear_search(arr, target):
    """O(n) - Linear search through array"""
    for i, value in enumerate(arr):
        if value == target:
            return i
    return -1

def find_max(arr):
    """O(n) - Finding maximum element"""
    if not arr:
        return None
    
    max_val = arr[0]
    for num in arr:
        if num > max_val:
            max_val = num
    return max_val

def sum_array(arr):
    """O(n) - Sum all elements"""
    total = 0
    for num in arr:
        total += num
    return total

print("""
Code Example:
    def find_max(arr):
        max_val = arr[0]
        for num in arr:  # Visits each element once
            if num > max_val:
                max_val = num
        return max_val
    
    def print_all(arr):
        for item in arr:  # O(n) - one loop through n items
            print(item)
""")

# ============================================================================
print("\n4. O(n log n) - LINEARITHMIC TIME")
print("-" * 80)
print("Description: Combination of linear and logarithmic growth")
print("Examples: Efficient sorting (merge sort, quick sort, heap sort)")
print("-" * 80)

def merge_sort(arr):
    """O(n log n) - Merge sort algorithm"""
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    """Helper function for merge sort"""
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort(arr):
    """O(n log n) average - Quick sort algorithm"""
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)

print("""
Code Example:
    def merge_sort(arr):
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = merge_sort(arr[:mid])   # log n divisions
        right = merge_sort(arr[mid:])
        
        return merge(left, right)      # O(n) merge at each level
    
    # Divides problem (log n) and processes all elements (n) at each level
""")

# ============================================================================
print("\n5. O(n²) - QUADRATIC TIME")
print("-" * 80)
print("Description: Time grows quadratically with input size")
print("Examples: Nested loops, bubble sort, insertion sort, selection sort")
print("-" * 80)

def bubble_sort(arr):
    """O(n²) - Bubble sort algorithm"""
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def find_duplicates(arr):
    """O(n²) - Find all duplicate pairs"""
    duplicates = []
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] == arr[j]:
                duplicates.append((i, j))
    return duplicates

def selection_sort(arr):
    """O(n²) - Selection sort algorithm"""
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

print("""
Code Example:
    def bubble_sort(arr):
        n = len(arr)
        for i in range(n):           # Outer loop: n times
            for j in range(n - i):    # Inner loop: n times
                if arr[j] > arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
        return arr
    
    # Two nested loops = O(n × n) = O(n²)
""")

# ============================================================================
print("\n6. O(n³) - CUBIC TIME")
print("-" * 80)
print("Description: Time grows cubically with input size")
print("Examples: Triple nested loops, certain matrix operations")
print("-" * 80)

def matrix_multiplication(A, B):
    """O(n³) - Naive matrix multiplication"""
    n = len(A)
    C = [[0] * n for _ in range(n)]
    
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
    
    return C

def find_triplet_sum(arr, target):
    """O(n³) - Find three numbers that sum to target"""
    n = len(arr)
    triplets = []
    
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if arr[i] + arr[j] + arr[k] == target:
                    triplets.append((arr[i], arr[j], arr[k]))
    
    return triplets

print("""
Code Example:
    def matrix_multiply(A, B):
        n = len(A)
        C = [[0] * n for _ in range(n)]
        
        for i in range(n):      # Loop 1: n times
            for j in range(n):  # Loop 2: n times
                for k in range(n):  # Loop 3: n times
                    C[i][j] += A[i][k] * B[k][j]
        
        return C
    
    # Three nested loops = O(n × n × n) = O(n³)
""")

# ============================================================================
print("\n7. O(2ⁿ) - EXPONENTIAL TIME")
print("-" * 80)
print("Description: Time doubles with each addition to input")
print("Examples: Recursive fibonacci, power set generation, brute force")
print("-" * 80)

def fibonacci_recursive(n):
    """O(2ⁿ) - Recursive fibonacci (inefficient)"""
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

def generate_subsets(arr):
    """O(2ⁿ) - Generate all subsets (power set)"""
    if not arr:
        return [[]]
    
    first = arr[0]
    rest_subsets = generate_subsets(arr[1:])
    
    new_subsets = [[first] + subset for subset in rest_subsets]
    return rest_subsets + new_subsets

def tower_of_hanoi(n, source, destination, auxiliary):
    """O(2ⁿ) - Tower of Hanoi solution"""
    if n == 1:
        return [(source, destination)]
    
    moves = []
    moves.extend(tower_of_hanoi(n - 1, source, auxiliary, destination))
    moves.append((source, destination))
    moves.extend(tower_of_hanoi(n - 1, auxiliary, destination, source))
    
    return moves

print("""
Code Example:
    def fibonacci(n):
        if n <= 1:
            return n
        return fibonacci(n-1) + fibonacci(n-2)  # Two recursive calls
    
    # Each call branches into 2 more calls
    # Tree depth is n, so 2^n total calls
    
    def all_subsets(arr):
        if not arr:
            return [[]]
        # For each element: include it or don't = 2^n possibilities
""")

# ============================================================================
print("\n8. O(n!) - FACTORIAL TIME")
print("-" * 80)
print("Description: Time grows factorially (extremely slow)")
print("Examples: Generating permutations, traveling salesman (brute force)")
print("-" * 80)

def generate_permutations(arr):
    """O(n!) - Generate all permutations"""
    if len(arr) <= 1:
        return [arr]
    
    perms = []
    for i in range(len(arr)):
        current = arr[i]
        remaining = arr[:i] + arr[i+1:]
        
        for perm in generate_permutations(remaining):
            perms.append([current] + perm)
    
    return perms

def traveling_salesman_brute_force(graph, start):
    """O(n!) - TSP brute force solution"""
    vertices = list(range(len(graph)))
    vertices.remove(start)
    min_path = float('inf')
    
    def get_all_perms(arr):
        if len(arr) <= 1:
            return [arr]
        result = []
        for i in range(len(arr)):
            for perm in get_all_perms(arr[:i] + arr[i+1:]):
                result.append([arr[i]] + perm)
        return result
    
    # Try all permutations of vertices
    for perm in get_all_perms(vertices):
        current_path = sum_path_weight(graph, [start] + perm + [start])
        min_path = min(min_path, current_path)
    
    return min_path

def sum_path_weight(graph, path):
    """Helper function to calculate path weight"""
    weight = 0
    for i in range(len(path) - 1):
        weight += graph[path[i]][path[i + 1]]
    return weight

print("""
Code Example:
    def permutations(arr):
        if len(arr) <= 1:
            return [arr]
        
        result = []
        for i in range(len(arr)):
            current = arr[i]
            remaining = arr[:i] + arr[i+1:]
            
            for perm in permutations(remaining):
                result.append([current] + perm)
        
        return result
    
    # For n items: n! = n × (n-1) × (n-2) × ... × 1 permutations
    # Example: 5! = 120, 10! = 3,628,800
""")

# ============================================================================
print("\n" + "="*80)
print("DEMONSTRATION WITH SAMPLE DATA")
print("="*80)

# Sample data
sample_array = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50]
sorted_array = sorted(sample_array)

print(f"\nOriginal array: {sample_array}")
print(f"Sorted array: {sorted_array}")

print("\n--- O(1) Examples ---")
print(f"First element: {constant_time_example(sample_array, 0)}")
print(f"Element at index 5: {constant_time_example(sample_array, 5)}")

print("\n--- O(log n) Examples ---")
print(f"Binary search for 22: Index {binary_search(sorted_array, 22)}")
print(f"Binary search for 90: Index {binary_search(sorted_array, 90)}")
print(f"Binary search for 100: Index {binary_search(sorted_array, 100)}")

print("\n--- O(n) Examples ---")
print(f"Linear search for 22: Index {linear_search(sample_array, 22)}")
print(f"Maximum value: {find_max(sample_array)}")
print(f"Sum of array: {sum_array(sample_array)}")

print("\n--- O(n log n) Examples ---")
print(f"Merge sort result: {merge_sort(sample_array.copy())}")
print(f"Quick sort result: {quick_sort(sample_array.copy())}")

print("\n--- O(n²) Examples ---")
small_array = [64, 34, 25, 12, 22]
print(f"Bubble sort on {small_array}: {bubble_sort(small_array.copy())}")
print(f"Selection sort on {small_array}: {selection_sort(small_array.copy())}")

print("\n--- O(2ⁿ) Examples ---")
print(f"Fibonacci(5): {fibonacci_recursive(5)}")
print(f"Fibonacci(10): {fibonacci_recursive(10)}")
small_set = [1, 2, 3]
print(f"All subsets of {small_set}: {generate_subsets(small_set)}")

print("\n--- O(n!) Examples ---")
tiny_array = [1, 2, 3]
print(f"All permutations of {tiny_array}:")
for perm in generate_permutations(tiny_array):
    print(f"  {perm}")

# ============================================================================
# Generate visualizations
print("\n" + "="*80)
print("GENERATING VISUAL DIAGRAMS...")
print("="*80)

plot_big_o_comparison()
plot_complexity_chart()

print("\n✓ All visualizations generated successfully!")
print(f"  - big_o_comparison.png (complexity curves)")
print(f"  - big_o_rankings.png (performance rankings)")
print("\n" + "="*80)
print("SUMMARY: BIG O COMPLEXITY CHEAT SHEET")
print("="*80)
print("""
Excellent:
  O(1)      - Constant     - Array access, hash lookup
  O(log n)  - Logarithmic  - Binary search, balanced trees

Good:
  O(n)      - Linear       - Simple loops, linear search
  O(n log n)- Linearithmic - Merge sort, heap sort, quick sort (avg)

Fair:
  O(n²)     - Quadratic    - Nested loops, bubble sort

Bad:
  O(n³)     - Cubic        - Triple nested loops
  O(2ⁿ)     - Exponential  - Recursive fibonacci, subsets
  O(n!)     - Factorial    - Permutations, TSP brute force

KEY PRINCIPLES:
1. Drop constants: O(2n) → O(n)
2. Drop non-dominant terms: O(n² + n) → O(n²)
3. Different inputs use different variables: O(a + b) or O(a × b)
4. Focus on worst-case scenario unless specified otherwise
""")
print("="*80)
