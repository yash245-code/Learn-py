# Now it is time to get started with lists

#1. Creating, Indexing and Slicing
from calendar import c
from enum import unique


fruits = ['apple', 'banana','cherry', 'mango', 'kiwi']
print(fruits[0], fruits[-1])
print(fruits[1:4])
print(fruits[::2])
print(fruits[::-1])
print(len(fruits))

#2. Adding Items
nums = [10, 20]
nums.append(30)
nums.insert(1, 15)
nums.extend([40, 50])
print(nums)
print(nums + [60])
print([0] * 3)
# For gap between programs.
print()

#3. Removing Items
items = ['a', 'b', 'c', 'd', 'e', 'f']
print(items)
items.remove('b')
print(items)
print(items.pop())
print(items)
print(items.pop(0))
del items[1]
print(items)
items.clear()
print(items)
# For gap between programs.
print()

#4. Sorting and Reversing
nums = [5, 2, 9, 1, 7]
nums.sort()
print(nums)
nums.sort(reverse=True)
print(nums)
words = ['pea', 'fig', 'banana', 'kiwi']
print(sorted(words))
print(sorted(words, key=len))
print(words)
# For gap between programs.
print()

#5. Looping and Statistics
marks = [78, 92, 65, 88, 71]
for i,m in enumerate(marks, start=1):
    print(f"Subject {i}: {m}")
print('Total\t: ', sum(marks))
print('Average\t: ',sum(marks) / len(marks))
print('Highest\t: ', max(marks), 'at index', marks.index(max(marks)))
print('Lowest\t: ',min(marks))
# For gap between programs.
print()

#6. Alias vs Copy
a = [1, 2, 3]
b = a
c = a.copy()
b.append(4)
print(a, b, c)
print(a is b, a is c)
x = [[1], [2]]
y = x.copy()
y[0].append(9)
print(x)
# For gap between programs.
print()

#7. Second largest number
nums = [14, 39, 7, 39, 25, 8]
unique = sorted(set(nums), reverse=True)
print('Second largest : ', unique[1] if len(unique)>1 else 'None')
largest = second = float('-inf')
for n in nums:
    if n > largest:
        second, largest = largest, n
    elif largest > n > second:
        second = n
print('Without sorting : ', second)
# For gap between programs.
print()

#8. Remove duplicate, keep order
data = [3, 1, 3, 2, 1, 5]
result = []
for i in data:
    if x not in result:
        result.append(x)
print(result)
print(list(dict.fromkeys(data)))
# For gap between programs.
print()

#9. Reverse and rotate.
nums = [1 ,2, 3, 4, 5, 6]
k = 3
print(nums[k:] + nums[:k])
print(nums[-k:] + nums[:-k])
rev = []
for x in nums:
    rev.insert(0, x)
print(rev)
# For gap between programs.
print()

#10. Nested List (Matrix)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for row in matrix:
    print(row, 'sum =', sum(row))
print(matrix[1][2])
transposed = []
for j in range(3):
    new_row = []
    for i in range(3):
        new_row.append(matrix[i][j])
    transposed.append(new_row)
print(transposed)

#. sagar
print("Hello my name is sagar joshi")
