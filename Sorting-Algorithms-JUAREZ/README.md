# Assessment 3.7: Sorting Algorithms

**Name used:** JUAREZ
**Sorting method:** Bubble Sort (ascending, A to Z)

## Algorithm for the Sorting Process

1. START.
2. Read the name: `JUAREZ`.
3. Create an empty array called `unsorted`.
4. For each character in the name:
   1. If the character is not a letter (a symbol), skip it.
   2. If the letter is already in `unsorted` (a duplicate), skip it.
   3. Otherwise, add the letter to the end of `unsorted`.
5. Display `unsorted`.
6. Copy `unsorted` into a new array called `sorted`.
7. Let `n` be the number of elements in `sorted`.
8. Repeat for `i` = 0 to `n - 2`:
   1. Set `swapped` = false.
   2. Repeat for `j` = 0 to `n - 2 - i`:
      1. If `sorted[j]` > `sorted[j + 1]`, swap them and set `swapped` = true.
   3. If `swapped` is false, stop looping (the array is already sorted).
9. Display `sorted`.
10. END.

## Result

```
Unsorted array: ['J', 'U', 'A', 'R', 'E', 'Z']
Sorted array:   ['A', 'E', 'J', 'R', 'U', 'Z']
```

## How to run

```
python main.py
```
