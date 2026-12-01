def merge_intervals(intervals):
    if not intervals:
        return []

    # Step 1: Sort intervals by start time
    intervals.sort(key=lambda x: x[0])

    # Step 2: Start merged list with the first interval
    merged = [intervals[0]]

    # Step 3: Loop through the remaining intervals
    for current in intervals[1:]:
        last = merged[-1]

        # If current starts before or when last ends, they overlap
        if current[0] <= last[1]:
            last[1] = max(last[1], current[1])
        else:
            merged.append(current)

    return merged


print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))  # [[1, 6], [8, 10], [15, 18]]
print(merge_intervals([[1, 4], [4, 5]]))                      # [[1, 5]]
print(merge_intervals([[6, 8], [1, 9], [2, 4]]))              # [[1, 9]]