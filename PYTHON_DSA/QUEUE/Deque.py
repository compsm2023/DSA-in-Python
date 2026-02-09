# implementation of deque uisng list 
# the deque is called as double ended queue
# In deque, both ends can be use for insertion and deletion
class Deque:
    # create the init method and initialised the "item" object
    def __init__(self):
        self.item=[]
    
    # creating the is_empty function for checking the queue is empty or not 

    def is_empty(self):
         return len(self.item)==0
    

    def insert_front(self,data):
        self.item.insert(0,data)
    
    def insert_rear(self,data):
        self.item.append(data)
    
    def delete_front(self):
        if not self.is_empty():
            self.item.pop(0)
        else:
           raise IndexError("queue is empty")
    
    def delete_rear(self):
        if not self.is_empty():
            self.item.pop()
        else:
            raise IndexError("queue is empty")
    
    def get_front(self):
        if not self.is_empty():
            print("front element is:",self.item[0])
        else:
            raise IndexError("queue is empty")
    

    def get_rear(self):
        if not self.is_empty():
            print("rear element:",self.item[-1])
        else:
            raise IndexError("Queue is empty")
    
    def print_deque(self):
        if not self.is_empty():
            print("Deque=",self.item)
        else:
            raise IndexError("Queue is empty")
    
    def size(self):
        if not self.is_empty():
            print("size=",len(self.item))
        else:
            raise IndexError("Queue is empty")


d=Deque()
d.insert_rear(12)
d.insert_rear(11)
d.insert_front(33)
d.insert_front(99)
d.print_deque()
d.size()
d.get_front(),d.get_rear()