class Node():
    def __init__(self,val=0,next=None):
        self.val = val
        self.next = next

    def insert(self,head,node):
        ptr = head
        while ptr.next is not None:
            if ptr.next.val >= node.val:
                node.next = ptr.next
                ptr.next = node
                return
            else:
                ptr = ptr.next
        ptr.next = node
        return 
    
# def check_size(hash, i, arr):
#         count = 0
#         ptr = hash[i]
#         while ptr is not None:
#             count+=1
#             ptr = ptr.next
#         if count >= 5:
#             new_hash = [None for _ in range(len(hash)*2)]
#             chaining(hash,arr)
#             return new_hash, 0
#         else:
#             return hash, 1

def chaining(hash,arr):
        for value in arr:
            idx = value%len(hash)
            count = 0
            ptr = hash[idx]
            while ptr is not None:
                count+=1
                ptr = ptr.next
            if count >= 5:
                new_hash = [None for _ in range(len(hash)*2)]
                chaining(new_hash,arr)
                return new_hash
            else:
                newnode = Node(value)
                if hash[idx] is None:
                    hash[idx] = newnode
                else:
                    if hash[idx].val <= newnode.val:
                            newnode.insert(hash[idx],newnode)
                    else:
                            newnode.next = hash[idx]
                            hash[idx] = newnode
        return hash
                

hash = [None for _ in range(10)]
n = int(input())
arr = [int(input()) for i in range(n) ]

hash = chaining(hash,arr)

for i in range(len(hash)):
    print(i,end=". ")
    if hash[i] is not None and hash[i].next is not None:
        ptr = hash[i]
        while ptr.next is not None:
            print(ptr.val, end=" --> ")
            ptr = ptr.next
        print(ptr.val, end =" |END\n")
    else:
        try:
            print(hash[i].val)
        except:
            print("None")