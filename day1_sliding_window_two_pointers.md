# 📘 Day 1: Sliding Window & Two Pointers

## 🎯 Learning Objectives
By the end of this lecture, you will:
- Master the sliding window technique for array/string problems
- Understand two pointers approach for optimization
- Solve complex problems with O(n) time complexity
- Recognize when to apply these patterns in interviews

---

## 📚 Table of Contents
1. [Introduction & Core Concepts](#introduction--core-concepts)
2. [Sliding Window Technique](#sliding-window-technique)
3. [Two Pointers Technique](#two-pointers-technique)
4. [Problem 1: Maximum Subarray (Kadane's Algorithm)](#problem-1-maximum-subarray-kadanes-algorithm)
5. [Problem 2: Container With Most Water](#problem-2-container-with-most-water)
6. [Concept Recap](#concept-recap)
7. [Common Mistakes & Interview Tips](#common-mistakes--interview-tips)
8. [Mini Practice Problems](#mini-practice-problems)
9. [Challenge Task](#challenge-task)
10. [Real-world Analogy](#real-world-analogy)
11. [Next Day Preview](#next-day-preview)

---

## 🌟 Introduction & Core Concepts

### What are Sliding Window & Two Pointers?

**Sliding Window** is a technique where we maintain a "window" of elements and slide it across the data structure to find optimal solutions.

**Two Pointers** uses two references to traverse data from different positions, often reducing time complexity from O(n²) to O(n).

### When to Use These Techniques?
- **Sliding Window**: Subarray/substring problems, finding max/min in ranges
- **Two Pointers**: Sorted arrays, palindromes, pair finding, merging

---

## 🪟 Sliding Window Technique

### Fixed Size Window
```
Array: [1, 2, 3, 4, 5, 6]
Window size: 3

Step 1: [1, 2, 3] | 4, 5, 6
Step 2:  1, [2, 3, 4] | 5, 6
Step 3:  1, 2, [3, 4, 5] | 6
Step 4:  1, 2, 3, [4, 5, 6]
```

### Variable Size Window
```
Expand window when condition not met
Shrink window when condition met
```

### Template Code
```python
def sliding_window_template(arr):
    left = 0
    result = 0
    
    for right in range(len(arr)):
        # Expand window by including arr[right]
        
        # Shrink window if needed
        while condition_not_met:
            # Remove arr[left] from window
            left += 1
        
        # Update result with current window
        result = max(result, right - left + 1)
    
    return result
```

---

## 👥 Two Pointers Technique

### Opposite Direction (Most Common)
```
Array: [1, 2, 3, 4, 5]
        ↑           ↑
       left       right
```

### Same Direction
```
Array: [1, 2, 3, 4, 5]
        ↑   ↑
      slow fast
```

### Template Code
```python
def two_pointers_template(arr):
    left, right = 0, len(arr) - 1
    
    while left < right:
        if condition_met:
            # Process current pair
            left += 1
            right -= 1
        elif need_larger_sum:
            left += 1
        else:
            right -= 1
    
    return result
```

---

## 🔥 Problem 1: Maximum Subarray (Kadane's Algorithm)

### Problem Statement
Given an integer array `nums`, find the contiguous subarray with the largest sum and return its sum.

**Example:**
```
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: [4,-1,2,1] has the largest sum = 6
```

### Step-by-Step Logic

#### Brute Force Approach (O(n²))
```python
def max_subarray_brute_force(nums):
    max_sum = float('-inf')
    
    for i in range(len(nums)):
        current_sum = 0
        for j in range(i, len(nums)):
            current_sum += nums[j]
            max_sum = max(max_sum, current_sum)
    
    return max_sum
```

#### Optimized Approach: Kadane's Algorithm (O(n))
**Key Insight:** At each position, decide whether to:
1. Start a new subarray from current element
2. Extend the existing subarray

```python
def max_subarray(nums):
    """
    Kadane's Algorithm - Dynamic Programming approach
    Time: O(n), Space: O(1)
    """
    if not nums:
        return 0
    
    max_sum = nums[0]  # Global maximum
    current_sum = nums[0]  # Current subarray sum
    
    for i in range(1, len(nums)):
        # Either start new subarray or extend current one
        current_sum = max(nums[i], current_sum + nums[i])
        
        # Update global maximum
        max_sum = max(max_sum, current_sum)
    
    return max_sum
```

### Dry Run Example
```
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

i=0: current_sum = -2, max_sum = -2
i=1: current_sum = max(1, -2+1) = 1, max_sum = 1
i=2: current_sum = max(-3, 1-3) = -2, max_sum = 1
i=3: current_sum = max(4, -2+4) = 4, max_sum = 4
i=4: current_sum = max(-1, 4-1) = 3, max_sum = 4
i=5: current_sum = max(2, 3+2) = 5, max_sum = 5
i=6: current_sum = max(1, 5+1) = 6, max_sum = 6
i=7: current_sum = max(-5, 6-5) = 1, max_sum = 6
i=8: current_sum = max(4, 1+4) = 5, max_sum = 6

Result: 6
```

### Visualization
```
Array: [-2,  1, -3,  4, -1,  2,  1, -5,  4]
        ↓   ↓   ↓   ↓   ↓   ↓   ↓   ↓   ↓
Sum:   -2   1  -2   4   3   5   6   1   5
Max:   -2   1   1   4   4   5   6   6   6

Best subarray: [4, -1, 2, 1] = 6
```

### Complexity Analysis
- **Time Complexity:** O(n) - single pass through array
- **Space Complexity:** O(1) - only using two variables

---

## 💧 Problem 2: Container With Most Water

### Problem Statement
Given `n` non-negative integers representing heights, find two lines that form a container holding the most water.

**Example:**
```
Input: height = [1,8,6,2,5,4,8,3,7]
Output: 49
Explanation: Lines at index 1 and 8 form container with area = 7 * (8-1) = 49
```

### Step-by-Step Logic

#### Brute Force Approach (O(n²))
```python
def max_area_brute_force(height):
    max_water = 0
    
    for i in range(len(height)):
        for j in range(i + 1, len(height)):
            width = j - i
            min_height = min(height[i], height[j])
            water = width * min_height
            max_water = max(max_water, water)
    
    return max_water
```

#### Optimized Approach: Two Pointers (O(n))
**Key Insight:** Start with widest container, then move the pointer with smaller height inward.

```python
def max_area(height):
    """
    Two Pointers approach
    Time: O(n), Space: O(1)
    """
    if len(height) < 2:
        return 0
    
    left, right = 0, len(height) - 1
    max_water = 0
    
    while left < right:
        # Calculate current area
        width = right - left
        current_height = min(height[left], height[right])
        current_area = width * current_height
        
        # Update maximum
        max_water = max(max_water, current_area)
        
        # Move pointer with smaller height
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    
    return max_water
```

### Why Move the Smaller Height Pointer?
Moving the pointer with larger height will only decrease width without possibility of increasing height, so area can only decrease.

### Dry Run Example
```
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
          ↑                       ↑
        left=0                 right=8

Step 1: area = (8-0) * min(1,7) = 8 * 1 = 8, move left (smaller)
Step 2: left=1, right=8, area = 7 * min(8,7) = 7 * 7 = 49, move right
Step 3: left=1, right=7, area = 6 * min(8,3) = 6 * 3 = 18, move right
Step 4: left=1, right=6, area = 5 * min(8,8) = 5 * 8 = 40, move either
...continue until left >= right

Maximum area: 49
```

### Visualization
```
Index:  0  1  2  3  4  5  6  7  8
Height: 1  8  6  2  5  4  8  3  7
        |  █  █  █  █  █  █  █  █
        |  █  █  |  █  █  █  |  █
        |  █  █  |  █  █  █  |  █
        |  █  █  |  █  █  █  |  █
        |  █  █  |  █  █  █  |  █
        |  █  █  |  █  █  █  |  █
        |  █  █  |  █  █  █  |  █
        |  █  █  |  █  █  █  |  █

Best container: between index 1 and 8
Area = 7 * min(8,7) = 49
```

### Complexity Analysis
- **Time Complexity:** O(n) - each element visited at most once
- **Space Complexity:** O(1) - only using two pointers

---

## 📝 Concept Recap

### Key Takeaways

#### Sliding Window
- **Use for:** Subarray/substring problems with contiguous elements
- **Types:** Fixed size vs variable size
- **Pattern:** Expand right, shrink left when needed
- **Complexity:** Usually O(n) time, O(1) space

#### Two Pointers
- **Use for:** Pair finding, sorted arrays, palindromes
- **Types:** Opposite direction vs same direction
- **Pattern:** Move pointers based on comparison logic
- **Complexity:** Reduces O(n²) to O(n)

#### Kadane's Algorithm
- **Core idea:** At each position, choose to start new or extend existing
- **Formula:** `current_sum = max(nums[i], current_sum + nums[i])`
- **Applications:** Maximum subarray, maximum product subarray

---

## ⚠️ Common Mistakes & Interview Tips

### Common Mistakes
1. **Off-by-one errors** in window boundaries
2. **Forgetting edge cases** (empty arrays, single elements)
3. **Not handling negative numbers** properly in Kadane's
4. **Moving wrong pointer** in two pointers approach
5. **Infinite loops** when window conditions are incorrect

### Interview Tips
1. **Always clarify constraints** (array size, value ranges)
2. **Start with brute force** then optimize
3. **Draw examples** to visualize the approach
4. **Test with edge cases** (empty, single element, all negative)
5. **Explain time/space complexity** clearly
6. **Code incrementally** and test each part

### Debugging Checklist
- [ ] Are array bounds correct?
- [ ] Is the window/pointer movement logic right?
- [ ] Are edge cases handled?
- [ ] Is the result variable updated correctly?

---

## 🏃‍♂️ Mini Practice Problems

### Problem 1: Longest Substring Without Repeating Characters
```python
def length_of_longest_substring(s):
    # Your code here - use sliding window
    pass
```

### Problem 2: Two Sum (Sorted Array)
```python
def two_sum_sorted(numbers, target):
    # Your code here - use two pointers
    pass
```

### Problem 3: Maximum Average Subarray
```python
def find_max_average(nums, k):
    # Your code here - use fixed sliding window
    pass
```

---

## 🚀 Challenge Task

### Problem: Minimum Window Substring
Given strings `s` and `t`, return the minimum window substring of `s` such that every character in `t` is included in the window.

**Example:**
```
Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
```

**Hint:** Use variable sliding window with character frequency tracking.

---

## 🌍 Real-world Analogy

### Sliding Window = Security Camera
Imagine a security camera that can only monitor a fixed section of a hallway:
- **Fixed Window:** Camera covers exactly 3 doors, slides along hallway
- **Variable Window:** Camera zooms in/out based on activity level
- **Goal:** Find the section with most/least activity

### Two Pointers = Meeting in the Middle
Like two people walking toward each other from opposite ends of a bridge:
- **Start:** Maximum distance apart
- **Move:** Based on what each person sees
- **Goal:** Find optimal meeting point
- **Efficiency:** Cover entire bridge in half the time

---

## 🔮 Next Day Preview

### Day 2: Hash Tables & Hash Maps
Tomorrow we'll explore:
- **Hash function design** and collision handling
- **LeetCode problems:** Two Sum, Group Anagrams, Longest Consecutive Sequence
- **Advanced techniques:** Rolling hash, consistent hashing
- **Real-world applications:** Caching, database indexing

**Preparation:** Review basic hash table operations and think about how you'd implement a dictionary from scratch.

---

## 📊 Summary Statistics
- **Concepts Covered:** 2 major techniques
- **Problems Solved:** 2 LeetCode problems
- **Time Complexity Improved:** O(n²) → O(n)
- **Code Examples:** 8+ implementations
- **Practice Problems:** 4 exercises

**Next Steps:** Practice the mini problems, attempt the challenge task, and review the concepts before Day 2!
