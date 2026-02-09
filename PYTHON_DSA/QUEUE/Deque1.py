# implementation of Deque using doubly linked list concept

class Node:
    def __init__(self,prev=None,item=None,next=None):
        self.prev=prev
        self.item=item
        self.next=next

class Deque:
    def __init__(self):
        self.front=None
        self.rear=None
        self.item_count=0

    def is_empty(self):
        return self.item_count==0
    
    def insert_front(self,data):
        n=Node(None,data,self.front)
        if self.is_empty(): 
            self.rear=n
        else:
            self.front.prev=n
        self.front=n
        self.item_count+=1

    def insert_rear(self,data):
        n=Node(self.rear,data,None)
        if self.is_empty():
            self.front=n
        else:
            self.rear.next=n
        self.rear=n
        self.item_count+=1

    def delete_front(self):
        if  self.is_empty():
            raise IndexError("Queue is Empty") 
        elif self.front==self.rear:
            self.front=None
            self.rear=None
        else:
            self.front=self.front.next
            self.front.prev=None
        self.item_count-=1    

    def delete_rear(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        elif self.rear==self.front:
            self.rear=None
            self.front=None
        else:
            self.rear=self.rear.prev
            self.rear.next=None
        self.item_count-=1
    
    def get_front(self):
        if self.is_empty():
            raise IndexError("Queue is Empty")
        else:
            return self.front.item
    def get_rear(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        else:
            return self.rear.item
    
    def size(self):
        return self.item_count
    
    def __iter__(self):
        self._temp=self.front
        return self
    
    def __next__(self):
        if self._temp is None:
            raise StopIteration
        item=self._temp.item
        self._temp=self._temp.next
        return item
d2=Deque()
d2.insert_front(12)
d2.insert_front(13)
d2.insert_rear(14)

print(f"[{d2.get_front(),d2.get_rear()}]")
d2.delete_front()
print(f"[{d2.get_front(),d2.get_rear()}]")
d2.delete_rear()

print(f"[{d2.get_front(),d2.get_rear()}]")
for x in d2:
    print( x,end=' ')
print()
