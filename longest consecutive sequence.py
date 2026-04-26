def longest_consecutive(nums):
    num_set = set(nums)
    longest = 0

    for num in num_set:
        
        if num - 1 not in num_set:
            length = 1
            while num + length in num_set:
                length += 1
            longest = max(longest, length)

    return longest
arr = list(map(int, input("Enter numbers separated by space: ").split()))
result = longest_consecutive(arr)
print("Length of longest consecutive sequence:", result)
