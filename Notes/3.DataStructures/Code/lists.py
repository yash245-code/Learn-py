# Now it is time to get started with lists

#1. Creating, Indexing and Slicing
from calendar import c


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
