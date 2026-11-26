"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""

import random
from copy import deepcopy
import json


def bubble_sort(lst: list):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # i basically tracks the number of indices at the end of the list that have been
    # properly sorted
    for i in range(len(lst)):
        # each iteration of the inner loop requires one less check at the end of the list
        for j in range(len(lst) - i - 1):
            # if index j is greater than the following index, swap values
            if lst[j] > lst[j + 1]:
                val = lst[j + 1]  # temporarily store next index value
                lst[j + 1] = lst[j]  # set next index to current index j's value
                lst[j] = val  # set current index j to the temp value


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # if the length of the list is greater than 1, we need to split again
    # whole list
    if len(lst) > 1:
        # determine the midpoint of the list
        mid = (len(lst) - 1) // 2

        # pass only the lower portion of the list to merge sort, will return sorted
        left = merge_sort(lst[: mid + 1])
        # pass only the uppoer portion of the list to merge sort, will return sorted
        right = merge_sort(lst[mid + 1 :])

        # merge left and right returned list, creating one sorted list to return
        merged = merge(left, right)

        return merged
    else:
        # if len of the list is 1 or 0, just return the list (this handles empty lists)
        return lst


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    # both pointers start at index 0
    left_ptr = 0
    right_ptr = 0

    merged = []  # create list to add values to in order
    # while neither pointer has reached the end of its list, continue comparisons
    while left_ptr < len(left) and right_ptr < len(right):
        if left[left_ptr] < right[right_ptr]:
            # if left list at ptr is less than right list at ptr, add to merged
            # and move to the next index in left list
            merged.append(left[left_ptr])
            left_ptr += 1
        elif right[right_ptr] < left[left_ptr]:
            # if right list at ptr is less than left list at ptr, add to merged
            # and move to the next index in right list
            merged.append(right[right_ptr])
            right_ptr += 1
        else:
            # if the values are equal, both can be added and both left and right
            # pointer can be incremented
            merged.append(left[left_ptr])
            merged.append(right[right_ptr])
            left_ptr += 1
            right_ptr += 1

    # After the above loop, one of the two lists may still have values left to add.
    # The loops below will loop through the remaining values in a list (if any) and
    # add them to the merged list
    while left_ptr < len(left):
        merged.append(left[left_ptr])
        left_ptr += 1
    while right_ptr < len(right):
        merged.append(right[right_ptr])
        right_ptr += 1

    # return merged, sorted list
    return merged


def demo_sort(low=1, high=500, count=20, lst: list | None = None):
    """Demonstrate sorting algorithms on a list.

    Create a list of values if a list is not passed. Print the original list,
    then print the result of passing the list through both Bubble Sort and
    Merge Sort algorithms."""
    # handle the chance that a list is passed to be sorted
    if lst is None:
        # generate random list of ints between low and how, with length of count
        lst = [random.randint(low, high) for _ in range(count)]
    # print original list
    print(f"Original:      {lst}")

    # run the list through python's sorted method, and compare against custom sort outputs
    sorted_orig = list(sorted(lst))

    # deep copy original list to 2 other variables
    bb_sort = list(deepcopy(lst))
    m_sort = list(deepcopy(lst))

    # run the new vars through bubble sort and merge sort
    bubble_sort(bb_sort)
    m_sort = merge_sort(m_sort)

    # output the sorted lists
    print(f"Bubble Sorted: {bb_sort}")
    print(f"Bubble Sort Matches Python Sorted output: {bb_sort == sorted_orig}")
    print(f"Merge Sorted:  {m_sort}")
    print(f"Merge Sort Matches Python Sorted output: {m_sort == sorted_orig}")


def merge_sort_by_key(lst, sort_key):
    # if the length of the list is greater than 1, we need to split again
    # whole list
    if len(lst) > 1:
        # determine the midpoint of the list
        mid = (len(lst) - 1) // 2

        # pass only the lower portion of the list to merge sort, will return sorted
        left = merge_sort_by_key(lst[: mid + 1], sort_key)
        # pass only the uppoer portion of the list to merge sort, will return sorted
        right = merge_sort_by_key(lst[mid + 1 :], sort_key)

        # merge left and right returned list, creating one sorted list to return
        merged = merge_by_key(left, right, sort_key)

        return merged
    else:
        # if len of the list is 1 or 0, just return the list (this handles empty lists)
        return lst


def merge_by_key(left, right, sort_key):
    # both pointers start at index 0
    left_ptr = 0
    right_ptr = 0

    merged = []
    while left_ptr < len(left) and right_ptr < len(right):
        if left[left_ptr][sort_key] < right[right_ptr][sort_key]:
            merged.append(left[left_ptr])
            left_ptr += 1
        elif right[right_ptr][sort_key] < left[left_ptr][sort_key]:
            merged.append(right[right_ptr])
            right_ptr += 1
        else:
            merged.append(left[left_ptr])
            merged.append(right[right_ptr])
            left_ptr += 1
            right_ptr += 1

    while left_ptr < len(left):
        merged.append(left[left_ptr])
        left_ptr += 1
    while right_ptr < len(right):
        merged.append(right[right_ptr])
        right_ptr += 1

    # return merged, sorted list
    return merged


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")

    demo_sort()

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")

    demo_sort(1000, 2000, 40)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    print("\nSort an empty list:\n")
    demo_sort(lst=[])

    # merge sort only calls recursive merge_sort methods and splits into partitions
    # if the length of the list is greater than 1. In this case, it is returned.
    # bubble sort, on the other hand, will simply not run through the for loop
    # because the length of the list is 0

    print("\nSort a pre-sorted list:\n")
    demo_sort(lst=list(range(2, 20, 2)))

    # Bubble sort will iterate as usual, but will not find any indices that need swapped.
    # Merge Sort will split partitions down to each partition having a single value, but
    # then the values will be merged back into the original order.

    print("\nSort a reverse-sorted list:\n")
    demo_sort(lst=list(range(20, 2, -2)))

    # Bubble sort works as intended, but since the list is reverse-sorted, it will require
    # many switches to sort in ascending order.
    # Merge sort works as intended, partitioning the list until each partition
    # is a single index. Then the partitions are merged in a sorted order. Reverse sorted list
    # do not break the original flow of the merge sort algorithm

    print("\n=== REAL WORLD SCENARIO ===")
    print("TODO: Create a real world sorting example.")

    # often when data is pulled from a source (database, another api, etc) it is unsorted
    metacritic = {
        "meta": {"status": 200, "total_results": 7, "page": 1, "platform_filter": "PC"},
        "results": [
            {
                "id": 4012,
                "title": "Cyberpunk 2077: Phantom Liberty",
                "release_year": 2023,
                "metascore": 89,
                "user_score": 7.8,
                "genres": ["RPG", "Action"],
            },
            {
                "id": 1094,
                "title": "Elden Ring",
                "release_year": 2022,
                "metascore": 94,
                "user_score": 8.1,
                "genres": ["Action RPG"],
            },
            {
                "id": 8831,
                "title": "Starfield",
                "release_year": 2023,
                "metascore": 85,
                "user_score": 6.8,
                "genres": ["RPG", "Sci-Fi"],
            },
            {
                "id": 5520,
                "title": "Baldur's Gate 3",
                "release_year": 2023,
                "metascore": 96,
                "user_score": 9.2,
                "genres": ["RPG", "Strategy"],
            },
            {
                "id": 9910,
                "title": "Hollow Knight: Silksong",
                "release_year": 2026,
                "metascore": 0,
                "user_score": None,
                "genres": ["Metroidvania"],
            },
            {
                "id": 3102,
                "title": "Redfall",
                "release_year": 2023,
                "metascore": 56,
                "user_score": 3.4,
                "genres": ["FPS"],
            },
            {
                "id": 7741,
                "title": "Hades II",
                "release_year": 2025,
                "metascore": 94,
                "user_score": 8.9,
                "genres": ["Roguelike", "Action"],
            },
        ],
    }

    metacritic["results"] = merge_sort_by_key(metacritic["results"], "metascore")

    print("Sort metacritic API results by review score:")
    print(json.dumps(metacritic, indent=4))


if __name__ == "__main__":
    main()
