
hash = [None for _ in range(10)]
n = int(input())
arr = [int(input()) for i in range(n) ]
print("___________________________________")
for value in arr:
    idx = value%10
    if hash[idx] is None:
        hash[idx] = value
    else:
        for i in range(10):
            idx = (value+i*i)%10
            if hash[idx] is None:
                hash[idx] = value
                break
            else:
                continue

for i in range(10):
    print(hash[i])
        