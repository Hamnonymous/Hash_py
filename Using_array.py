n = int(input())
arr = [int(input()) for i in range(n) ]
hash = [0,0,0,0,0,0,0,0,0,0,0,0]

for i in range(n):
    hash[arr[i]]+=1

for i in range(n):
    m = int(input())
    print(hash[m])