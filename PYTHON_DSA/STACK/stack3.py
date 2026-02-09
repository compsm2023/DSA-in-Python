# IMPLEMENTATION OF STACK USING THE CREATED LINKED_LIST 
from PYTHON_DSA.LINKED_LIST.SINGLY_LIST import SLL1

class Stack:
    def __init__(self):
        self.mylist=SLL1()
        self.item_count=0
    def is_empty(self):
        return self.mylist.isempty()
    def push(self,data):
        self.mylist.insert_at_start(data)
        self.item_count+=1
    def pop(self):
        if not self.is_empty():
            self.mylist.delet_first()
            self.item_count-=1
    def peek(self):
        if not self.is_empty():
            return self.mylist.start.item
    def size(self):
        return self.item_count
s=Stack()
s.push(10)
s.push(20)
s.push(30)
print("top element is",s.peek())
s.pop()
print("Top element is",s.peek())    
print()