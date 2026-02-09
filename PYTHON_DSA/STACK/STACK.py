# IMPLEMENTATION OF STACK USING LIST 



class Stack:
    def __init__(self):
        self.stacker=[]
        
    def push (self,data):
        self.stacker.append(data)
    def print_stack(self):
        if not self.is_empty():
            print("the stack is",self.stacker)
    def pop_stack(self):
        if not self.is_empty():
            self.stacker.pop()
            print("The last element is deleted from the stack")
        else:
            print("Stack is empty, cannot pop")

    def top_stack(self):
        if not self.is_empty():
            print("the last element in the stack is ",self.stacker[-1] ) 
        else:
            print("Stack is empty, no top element")
    def is_empty(self):
        return len(self.stacker) == 0
    def size_of_stack(self):
        print(len(self.stacker))
s=Stack()
s.push(10)
s.push(122)
s.push(1)
s.push(2)
s.top_stack()
s.print_stack()
s.pop_stack()
s.top_stack()
s.print_stack()
s.pop_stack()
s.print_stack()
s.top_stack()
s.pop_stack()    
s.print_stack()
s.is_empty()
s.pop_stack()    
s.is_empty()
s.size_of_stack()