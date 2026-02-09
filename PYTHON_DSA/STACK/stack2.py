# implementing  of stack using linked list concept
class Node():
    def __init__(self, item=None,next=None):
        self.item=item
        self.next=next
    
class Stack():
    def __init__(self):
        self.start=None
        self.item_count=0
    def is_empty(self):
        return self.start==None
    def push(self,data):
        n=Node(data,self.start)
        self.start=n
        self.item_count+=1
    def pop(self):
        if not self.is_empty():
            data=self.start.item
            self.start=self.start.next
            self.item_count-=1
            return data
        else:
            raise IndexError("Stack is empty")
    def peek(self):
        if not self.is_empty():
            return self.start.item 
        else:
            raise self.is_empty()
    def size(self):
        return self.item_count
    
    
s2=Stack()
s2.push(10)
s2.push(20)
s2.push(30)
print("total elements ",s2.size())
print("pop was=",s2.pop())
