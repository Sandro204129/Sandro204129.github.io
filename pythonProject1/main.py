a = input()
if len(a) == 5:
    print(a[::-1])
else:
    print(a[:-5] + a[:-4:-1])