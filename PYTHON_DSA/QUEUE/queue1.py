# Implementation of Queue using List
class Queue:
    def __init__(self):
        self.queuee=[]

    def enqueue(self,data):
        self.queuee.append(data)

    def dequeue(self):
        if not self.is_empty():
            self.queuee.pop(0)      
        else:
            raise IndexError("queue is empty")

    def get_front(self):
        if not self.is_empty():
            print("the front element of queue is ", self.queuee[0])
        else:
             raise IndexError("queue is empty")
    
    def get_rear(self):
        if not self.is_empty():
           print("The rear element of the list is ",self.queuee[-1])
        else:
            raise IndexError("there is no element in the list") 
    def size(self):
        if not self.is_empty():
            print("The size of queue is ",len(self.queuee))
        else:
            return 0

    def print_queue(self):
        if not self.is_empty():
            print("the queue is",self.queuee)
        else:
            print("Queue is empty")

    def is_empty(self):
        return len(self.queuee)==0
         
q=Queue()
q.enqueue(12)
q.enqueue(13)
q.enqueue(14)
q.enqueue(11)
q.print_queue()
q.dequeue()
q.print_queue() 
q.enqueue(131)
q.print_queue()
q.get_front()
q.get_rear()
q.size()