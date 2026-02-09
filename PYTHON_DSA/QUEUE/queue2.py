# implemention of queue using  Singly linklist 

class Node:
    def __init__(self,item=None,next=None):
        self.item=item
        self.next=next

class Queue:
    def __init__(self):
        self.front=None
        self.rear=None
        self.item_count=0

    def is_empty(self):
        return self.front is None
    
    def enqueue(self,data):
        n=Node(data)
        if self.is_empty():
            self.front=n
        else:
            self.rear.next=n
        self.rear=n
        self.item_count+=1
        return 

    def dequeue(self):
        if self.is_empty():
            raise IndexError("empty Queue")
        elif self.front== self.rear:
            self.front=None  # represents the deleting the entire queue 
            self.rear=None  # represents the deleting the entire queue
        else:
            self.front=self.front.next
        self.item_count-=1

    def get_front(self):
        if self.is_empty():
             raise IndexError("Empty Queue")
        else:
            return self.front.item
        

    def get_rear(self):
        if self.is_empty():
             raise IndexError("Empty Queue")
        else:
            return self.rear.item

    def __iter__(self):
        self._temp=self.front
        return self
    def __next__(self):
        if self._temp is None:
            raise StopIteration
        item=self._temp.item
        self._temp=self._temp.next
        return item

q2=Queue()
q2.enqueue(12)
q2.enqueue(13)
q2.enqueue(14)

print(f"[{q2.get_front(),q2.get_rear()}]")
q2.dequeue()
print(f"[{q2.get_front(),q2.get_rear()}]")
q2.dequeue()

print(f"[{q2.get_front(),q2.get_rear()}]")
for x in q2:
    print( x,end=' ')
print()

