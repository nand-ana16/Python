#11. Prompt the user for a list of integers. For all values greater than 100, store 'over' instead.

nums = list(map(int, input("Enter integers separated by spaces: ").split()))
result = []
for n in nums:
    if n > 100:
        result.append("over")
    else:
        result.append(n)
print("Modified list:", result)
