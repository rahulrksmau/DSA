from typing import *

__all__ = ["insertion_sort", "bubble_sort", "selection_sort", "counting_sort"]


def insertion_sort(arr: List, cmp=None) -> None:
    """
    Insertion sort algorithm.
    Algo: a sub-list is maintained which is always sorted. whenever new element is introduced, it has to find its
    appropriate place So that sub-list should be sorted.

    :param arr: original array or list
    :param cmp: comparison logic
    :return: None

    Example-1:
    a = [7, 5, 4, 2, 9, 1, 6, 8]
    insertion_sort(a)
    sorted a = [1, 2, 4, 5, 6, 7, 8, 9]

    Example-2:
    a = [7, 5, 4, 2, 9, 1, 6, 8]
    insertion_sort(a, cmp=lambda x: x[0] < x[1])
    sorted a = [9, 8, 7, 6, 5, 4, 2, 1]

    Example-3:
    a = [[7, 5], [4, 2], [9, 1], [6, 8], [8, 3], [7, 1]]
    insertion_sort(a, cmp=lambda x: x[0][0] > x[1][0])  # compare using first element of each item
    sorted a = [[4, 2], [6, 8], [7, 5], [7, 1], [8, 3], [9, 1]]

    Example-4:
    a = [[7, 5], [4, 2], [9, 1], [6, 8], [8, 3], [7, 1]]
    insertion_sort(a, cmp=lambda x: x[0][1] > x[1][1])
    sorted a = [[9, 1], [7, 1], [4, 2], [8, 3], [7, 5], [6, 8]]
    """
    if not cmp:
        cmp = lambda x: x[0] > x[1]

    for i in range(1, len(arr)):
        hole = i
        key = arr[i]
        while hole > 0 and cmp([arr[hole - 1], key]):
            arr[hole] = arr[hole - 1]
            hole = hole - 1
        arr[hole] = key


def bubble_sort(arr: List, cmp=None) -> None:
    """
    Bubble sort algorithm
    With each iteration element has to compare with its adjacent element, then swap if fails the comparison.

    :param arr: original array or list
    :param cmp: sorting comparison logic function
    :return: None

    Example-1: ascending order sorting
        a = [7, 5, 4, 2, 9, 1, 6, 8]
        bubble_sort(a)
        sorted a = [8, 6, 1, 9, 2, 4, 5, 7]

    Example-2: descending order sorting
        a = [7, 5, 4, 2, 9, 1, 6, 8]
        bubble_sort(a, cmp=lambda x: x[0] < x[1])
        sorted a = [9, 8, 7, 6, 5, 4, 2, 1]

    Example-3: ascending using first element of each item
        a = [[7, 5], [4, 2], [9, 1], [6, 8], [8, 3], [7, 1]]
        bubble_sort(a, cmp=lambda x: x[0][0] > x[1][0])
        sorted a = [[4, 2], [6, 8], [7, 5], [7, 1], [8, 3], [9, 1]]

    Example-4: ascending using second element of each item
        a = [[7, 5], [4, 2], [9, 1], [6, 8], [8, 3], [7, 1]]
        bubble_sort(a, cmp=lambda x: x[0][1] > x[1][1])
        sorted a = [[9, 1], [7, 1], [4, 2], [8, 3], [7, 5], [6, 8]]
    """
    if not cmp:
        cmp = lambda x: x[0] > x[1]

    for _ in range(len(arr)):
        for i in range(len(arr) - 1):
            if cmp([arr[i],arr[i + 1]]):
                arr[i], arr[i + 1] = arr[i + 1], arr[i]


def selection_sort(arr: List, cmp=None) -> None:
    """
    Selection sort algorithm
    start first to end:
        find index of minimum element by iterating from current index to end
        swap if min index is not equal to current index
    :param arr: original array or list
    :param cmp: comparison logic
    :return: None

    Example-1:
    a = [7, 5, 4, 2, 9, 1, 6, 8]
    selection_sort(a)
    sorted a = [1, 2, 4, 5, 6, 7, 8, 9]

    Example-2:
    a = [7, 5, 4, 2, 9, 1, 6, 8]
    selection_sort(a, cmp=lambda x: x[0] < x[1])
    sorted a = [9, 8, 7, 6, 5, 4, 2, 1]

    Example-3:
    a = [[7, 5], [4, 2], [9, 1], [6, 8], [8, 3], [7, 1]]
    selection_sort(a, cmp=lambda x: x[0][0] > x[1][0])  # compare using first element of each item
    sorted a = [[4, 2], [6, 8], [7, 5], [7, 1], [8, 3], [9, 1]]

    Example-4:
    a = [[7, 5], [4, 2], [9, 1], [6, 8], [8, 3], [7, 1]]
    selection_sort(a, cmp=lambda x: x[0][1] > x[1][1])
    sorted a = [[9, 1], [7, 1], [4, 2], [8, 3], [7, 5], [6, 8]]
    """
    if not cmp:
        cmp = lambda x: x[0] > x[1]

    for i in range(len(arr)):
        min_idx = i
        for j in range(i, len(arr)):
            if cmp([arr[min_idx], arr[j]]):
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]


def counting_sort(arr: List, key: Callable = None, reverse: bool = False) -> None:
    """
    Counting sort algorithm - the only genuinely O(n + k) *linear-time* sort in this module.
    Unlike insertion/bubble/selection sort (all O(n^2) comparison sorts), counting sort never
    compares elements directly. Instead it counts how many times each integer key occurs,
    turns those counts into a prefix-sum "starting position" table, and places every element
    directly into its final slot. It only works when elements map to a bounded range of
    integer keys (k = high - low), and it trades O(k) extra space for the O(n + k) time.

    Algo:
        1. Map every element to an integer key (identity by default, or via `key`).
        2. Count occurrences of each key in a `counts` array sized to the key range.
        3. Turn `counts` into a running total, so `counts[x]` = index right after the last
           slot reserved for key `x`.
        4. Walk the input right-to-left, dropping each element into its reserved slot
           (walking right-to-left keeps equal keys in their original order, i.e. stable).
        5. Copy the result back into `arr` in place.

    :param arr: original array or list
    :param key: function extracting an integer sort key from each element (identity if None)
    :param reverse: sort descending instead of ascending
    :return: None

    Example-1:
    a = [7, 5, 4, 2, 9, 1, 6, 8]
    counting_sort(a)
    sorted a = [1, 2, 4, 5, 6, 7, 8, 9]

    Example-2:
    a = [7, 5, 4, 2, 9, 1, 6, 8]
    counting_sort(a, reverse=True)
    sorted a = [9, 8, 7, 6, 5, 4, 2, 1]

    Example-3:
    a = [[7, 5], [4, 2], [9, 1], [6, 8], [8, 3], [7, 1]]
    counting_sort(a, key=lambda x: x[0])  # sort using first element of each item
    sorted a = [[4, 2], [6, 8], [7, 5], [7, 1], [8, 3], [9, 1]]

    Example-4:
    a = [[7, 5], [4, 2], [9, 1], [6, 8], [8, 3], [7, 1]]
    counting_sort(a, key=lambda x: x[1])
    sorted a = [[9, 1], [7, 1], [4, 2], [8, 3], [7, 5], [6, 8]]
    """
    if key is None:
        key = lambda x: x

    if not arr:
        return

    keys = [key(item) for item in arr]
    low, high = min(keys), max(keys)

    counts = [0] * (high - low + 1)
    for k in keys:
        counts[k - low] += 1
    for i in range(1, len(counts)):
        counts[i] += counts[i - 1]

    output = [None] * len(arr)
    for i in range(len(arr) - 1, -1, -1):
        bucket = keys[i] - low
        counts[bucket] -= 1
        output[counts[bucket]] = arr[i]

    if reverse:
        output.reverse()

    arr[:] = output
