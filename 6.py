#6. Enter 2 lists of integers. Check (a) Whether lists are of same length (b) Whether list sums to same value (c) Whether any value occur in both

list1= list(map(int, input("Enter first list of numbers: ").split()))
list2= list(map(int, input("Enter second list of numbers: ").split()))

if len(list1)==len(list2):
    print("Both lists are of the same length.")
else:
    print("Lists are of different lengths.")
if sum(list1)==sum(list2):
    print("Both lists have the same sum.")
else:
    print("Lists have different sums.")
    common_values = set(list1) & set(list2)
if common_values:
    print("Common values in both lists:", common_values)
else:
    print("No common values found.")
