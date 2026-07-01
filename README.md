# linear_sort

A small, from-scratch playground for learning and comparing classic sorting
algorithms in Python. Each algorithm sorts a list **in place** and accepts an
optional comparison/key function so the same implementation can sort in
ascending order, descending order, or by a custom key (e.g. one field of a
list of tuples).

## Project structure

```
.
├── linear_sort/
│   ├── __init__.py
│   ├── algo.py        # sorting algorithm implementations
│   └── test_algo.py   # pytest test suite
├── requirements-dev.txt
└── pytest.ini
```

## Algorithms

| Algorithm         | Time complexity | Space | Comparison-based? |
|-------------------|:---------------:|:-----:|:------------------:|
| `insertion_sort`  | O(n^2)           | O(1)  | yes |
| `bubble_sort`     | O(n^2)           | O(1)  | yes |
| `selection_sort`  | O(n^2)           | O(1)  | yes |
| `counting_sort`   | O(n + k)         | O(n + k) | no |

`insertion_sort`, `bubble_sort`, and `selection_sort` are the classic
comparison-based sorts: they only ever ask "is A greater than B?" and are
therefore bounded below by O(n log n) in the average/worst case (here O(n^2)
due to their simple implementation).

`counting_sort` is the odd one out, and the reason this package is called
`linear_sort`: it never compares two elements. Instead it counts how many
times each integer key occurs (`k` = size of the key range) and uses those
counts to place every element directly into its final position, giving a true
**O(n + k)** linear-time sort. The trade-off is that it only works when
elements map to a bounded range of integer keys.

## Usage

```python
from linear_sort.algo import bubble_sort, counting_sort, insertion_sort, selection_sort

data = [7, 5, 4, 2, 9, 1, 6, 8]

insertion_sort(data)                       # ascending, in place
bubble_sort(data, cmp=lambda x: x[0] < x[1])  # descending
selection_sort(data)                       # ascending

pairs = [[7, 5], [4, 2], [9, 1], [6, 8], [8, 3], [7, 1]]
counting_sort(pairs, key=lambda x: x[1])   # sort by the 2nd element, ascending
counting_sort(pairs, key=lambda x: x[0], reverse=True)  # sort by 1st element, descending
```

## Development

Install dev dependencies and run the test suite:

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m pytest
```

## What to learn next

Ideas for extending this learning log with more sorting algorithms:

- **Merge sort** — O(n log n), divide and conquer, stable.
- **Quick sort** — O(n log n) average, in-place partitioning.
- **Heap sort** — O(n log n), O(1) extra space, uses a binary heap.
- **Radix sort** — another true linear-time sort (O(d * (n + k))), built by
  applying `counting_sort` digit-by-digit.
- **Bucket sort** — O(n) average case for uniformly distributed input.
