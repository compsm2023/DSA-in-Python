    # Write a program to insert 3 elements into a singly linked list and print all the elements.
class Node:
    def __init__(self, item=None,next=None):
        self.item=item
        self.next=next
        #item and next variable is created 
        
class SLL:
    def __init__(self,start=None):
        self.start=start
        
    def is_empty(self):
        return self.start==None
    
    def insert(self,data):
         n=Node(data,self.start)
         self.start=n
         
    def print_list(self):
        temp=self.start
        while temp is not None:
            print(temp.item,end=' ')
            temp=temp.next
            
mylist=SLL()
mylist.insert(10)
mylist.insert(20)
mylist.insert(30)
mylist.print_list()
