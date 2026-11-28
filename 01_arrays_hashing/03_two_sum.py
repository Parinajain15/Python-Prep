# O(n^2) solution

def two_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i,j]
print(two_sum([2, 7, 11, 15], 9))

# O(n) solution 

def two_sum(nums, target):
    seen = {}
    for i in range(len(nums)):
        needed = target - nums[i]
        if needed in seen:
            return [seen[needed],i]
        seen[nums[i]] = i 
