# break, continue, pass and loop else

#1. Break stop at first match :
for n in [4, 9, 15, 22, 30]:
    if n % 5 == 0 :
        print("First multiple of 5 : ", n)
        break

#2. continue : skip even numbers
for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i, end=" ")
print()

#3. pass as a placeholder
for i in range(3):
    pass
def if_not_ready_yet():
    pass
if True:
    pass
print("No errors, nothing happened")

#4. for-else : search with a "not found" message
names = ["Asha", "Ravi", "Meena"]
target = input("Search name : ")
for name in names:
    if name == target:
        print("Found !")
        break
else:
    print("Not Found !")

#5. while-else
n = 0
while n < 3:
    print("n =", n)
    n += 1
else:
    print("Loop ended normally")

#6. Prime check using for-else.
n = int(input("Enter a number : "))
if n < 2:
    print("not prime")
else :
    for i in range(2, int(n * 0.5) + 1):
        if n % i == 0:
            print("Not a prime, divisible by", i)
            break
    else:
        print("Prime")

#7. Continue sum only positive numbers.
data = [5, -3, 8, -1, 0, 12]
total = 0
for x in data:
    if x <= 0:
        continue
    total += x
print("Sum of positives : ", total)

#8. Sentinel value: stop when the user types 'done'
total = 0
while True:
    entry = input("Enter a number or enter('done') : ")
    if entry == "done":
        break
    total += float(entry)
print("Total = ",total)

#9. Fizzbuzz using continue
for i in range(1, 21):
    if i % 15 == 0:
        print("Fizzbuzz")
        continue
    if i % 3 == 0:
        print("Fizz")
        continue
    if i % 5 == 0:
        print("buzz")
        continue
    print(i)

#10. Breaking out of nested loops with a flag
found = False
for i in range(1, 10):
    for j in range(1, 10):
        if i * j == 42:
            print("Found :", i,"x", j)
            found = True
            break           # Leaves Inner loop only
    if found:
        break               # Leaves Outer loop
