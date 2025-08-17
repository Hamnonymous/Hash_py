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

hash = [None for _ in range(10)]
n = int(input())
arr = [int(input()) for i in range(n) ]

for value in arr:
    idx = value%10
    newnode = Node(value)
    if hash[idx] is None:
        hash[idx] = newnode
    else:
        if hash[idx].val <= newnode.val:
            newnode.insert(hash[idx],newnode)
        else:
            newnode.next = hash[idx]
            hash[idx] = newnode

for i in range(10):
    print(i+1,end=". ")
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