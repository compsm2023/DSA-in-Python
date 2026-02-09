#implementation of Priority Queue using list

class PriorityQueue:
    def __init__(self):
        self.item=[]
    def push(self,data,priority):
        index=0
        while index<len(self.item) and self.item[index][1]<=priority:
            index+=1
        return self.item.insert(index,(data,priority))
    def is_empty(self):
        return len(self.item)==0
    def pop(self):
        if self.is_empty():
            raise IndexError("PriorityQueue is empty")
        return self.item.pop(0)[0]

    def size(self):
        return len(self.item)

p=PriorityQueue()
p.push(21,4)
p.push(12,2)
p.push(43,6)
p.push(55,1)
p.push(31,2)

while not p.is_empty():
    print(p.pop())
    

