def missing_number(nums, n):
   
    array_sum = sum(nums[:len(nums)])
    expected_sum = (n*(n+1))//2
    missing_number = expected_sum - array_sum

    return missing_number 
print(missing_number([1, 2, 4, 5], 5))
print(missing_number([1], 2))