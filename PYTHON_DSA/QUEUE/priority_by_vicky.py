#Implementation of priority queue using singly linked list 
class Node:
    def __init__(self,item=None,priority=None,next=None):
        self.item=item
        self.priority=priority
        self.next=next

class PQ:
    def __init__(self):
        self.start=None
        self.item_count=0

    def insert(self,data,priority):
        n=Node(data,priority)
        if self.start==None:
           self.start=n
        elif priority < self.start.priority:
            n.next=self.start 
            self.start = n 
        else:
            temp=self.start
            while temp.next and temp.next.priority <= priority:
                temp=temp.next 
            n.next=temp.next
            temp.next=n
        self.item_count +=1


    def is_empty(self):
        return self.start==None

    def pop(self):
        if self.is_empty():
            raise IndexError("priority queue is empty")
        data=self.start.item
        self.start=self.start.next
        self.item_count -=1
        return data
    
    def size(self): 
        return self.item_count

p=PQ()

p.insert("vicky",4)
p.insert("rohit",2)
p.insert("suyash",6)
p.insert("prasad",1)
p.insert("aditya",2)

while not p.is_empty():
    print(p.pop())