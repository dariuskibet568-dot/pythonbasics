#While loop

number = 100
while number <= 105:
    print (number)
    number = number + 1
print()
print ("End")
print()

v = 10
while v > 4:
    print (v)
    v = v - 1
print()
print ("End")
print()

for x in range(100, 106):
    print (x)
print("End")
print()

for w in range(10, 0):
    print (w)

print("End")
print()

languages = ["Python", "Ruby", "Java", "Scala", "PHP"]
for lang in languages:
    print (lang)
print("End")
print()
#Break and continue statements

#Break
for e in range(10):
    if e == 5:
        break
    print (e)
print("END")
print()

#Continue
for r in range(30, 36):
    if r == 32:
      continue
    print(r)

