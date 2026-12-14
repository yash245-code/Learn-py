# Programs for pattern printing and nested loops

#1. Rectangle of stars.
rows, colu = 4, 8
for i in range(rows):
    for j in range(colu):
        print("*", end=" ")
    print()

#2. Right Triangle.
n = 5
for i in range(1, n+1):
    print("* "* i)
print()

#3. Inverted Triangle.
n = 5
for i in range(n, 0, -1):
    print("* " * i)

#4. Pyramid.
n = 5
for i in range(1, n+1):
    for j in range(i, i+1):
        print(" " * (n-i) + "*" * (2 * i - 1))

#5. Number Triangle.
n = 5
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")           # Altering the value of j will change the outcome of the piramid
    print()

#6. Diamond.
n = 5
for i in range(1, n+1):
    print(" " * (n-1) + "*" * (2 * i - 1))
for i in range(n-1, 0, -1):
    print(" " * (n-1) + "*" * (2 * i - 1))

#7. Hollow Square
n = 5
for i in range(n):
    for j in range(n):
        if i == 0  or i == n-1 or j == 0 or j == n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

#8. Multiplication Table Grid
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{ i * j:> 4}", end=" ")
    print()

#9. Floyd's Traingle
n = 5
num = 1
for i in range(1, n+1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()

#10. Pascals Traingle
n = 6
row = [1]
for _ in range(n):
    print(" ".join(map(str, row)).center(n * 4))
    row = [1] + [row[i] + row[ i + 1 ] for i in range(len(row) - 1)] + [1]
