# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?

Through this assignment, I learned the many different ways that lists can be sorted, and how common sorting algorithms differ in time complexity. Also, actually implementing the bubble and merge sort allowed me to think more critically about how the algorithms work. I tried to reference the textbook implementations as little as possible and force myself to work through the problem based on my understanding of how each algorithm works. This helped me have a deeper understanding of these sorting algorithms.

2. What challenges did you encounter, and how did you overcome them?

Merge sort in particular was a bit harder for me to implement and took a bit of trial and error. In particular, my original merge sort implementation did not have a condition to handle duplicate values. This resulted in an infinite loop within one of the while loops, waiting for left or right pointers to increment but those values would never change. I had a hunch that this was due to duplicate values selected in my random list generation. I added some logging to check if their were dups in a list and confirmed that the code only looped infinitely when the list had duplicate values. Then I added a condition to handle cases where the two values being compared were equal.

3. Compare and contrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.

Bubble sort uses nested loops, both of which will scale based on the count of values in the list being sorted. As such, bubble sort has O(N^2) time complexity. On the other hand, merge sort recursively splits the data set down to individual lists of single values, them merges them back together in sorted order. This splitting resembles how binary trees split the size of the search pool when searching down its branches. The time complexity for merge sort is O(N log(N)), which is considered an efficient sorting algorithm.

Bubble sort works well when sorting smaller data sets or data that is already nearly sorted. If sorting a pre-sorted or almost sorted array, Bubble sort can achieve O(n) complexity. When using merge sort, the list will be partitioned down to single-value lists, regardless of the state of the list. This means that merge sorts on a list of any size or sort status will have O(N log(N)). Also, when sorting data sets smaller than a few dozen values, bubble sort can execute faster than merge sort, making it a viable option. In almost all other cases, merge sort will be the superior choice.
