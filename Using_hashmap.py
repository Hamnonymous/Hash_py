n = int(input())
arr = [int(input()) for i in range(n) ]
hash = {x: 0 for x in arr}

for i in range(n):
    hash[arr[i]]+=1

for i in range(n):
    try:
        m = int(input())
        print(hash[m])
    except:
        print(0)