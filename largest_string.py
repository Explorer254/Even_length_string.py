t = []

while True:
    s = input("Enter a string(type stop to stop)")
    if s == "stop":
        break
    t.append(s)
t = tuple(t)

for i in t:
    if len(i) % 2 ==0:
        print(i)



