# O(n^2) solution - 
def second_largest(nums):
    distinct = []
    for num in nums:
        if num not in distinct:
            distinct.append(num)
    if len(distinct) < 2:
        return None
    first = float('-inf')
    second = float('-inf')
    for num in distinct:
        if num > first:
            second = first   # Old #1 becomes the new #2!
            first = num
        elif num > second:
            second = num
    return second
print(second_largest([12, 35, 1, 10, 34, 1]))  # Output: 34
print(second_largest([10, 10, 10]))            # Output: None

# O(n) solution - 
def second_largest(nums):
    distinct = set(nums)

    if len(distinct) < 2:
        return None

    first = float('-inf')
    second = float('-inf')
    for num in distinct:
        if num > first:
            second = first
            first = num
        elif num > second:
            second = num

    return second

print(second_largest([12, 35, 1, 10, 34, 1]))
print(second_largest([10, 10, 10]))