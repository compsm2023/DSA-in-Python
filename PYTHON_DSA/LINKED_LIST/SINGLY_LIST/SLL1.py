# creating the node 
class Node:
    def  __init__(self,item=None,next=None):
        self.item=item # item variable is created
        self.next=next # next variable is created

class SLL:
        def __init__(self,start=None):
            self.start=start
        def is_empty(self):   
           return  self.start==None
        def insert_at_start(self,data):
           n=Node(data,self.start)  #heare the  new node is created i.e n, here item= data, next=self.start 
           #self.start is the refferce variable off the starting node 
           
           self.start=n  
        #    why this==> self.start = n means now the possition of the ""head"" is  now new node i.e. n
        #    now the starting is the "n"
           
        def insert_at_last(self, data):
            n=Node(data) # next is none so we can't write it
            if not self.is_empty():
                temp=self.start
                while temp.next is not None:
                    temp=temp.next
                temp.next=n # reference of the new node
            else: # if the list is empty 
                self.start=n # beacause the list is empty the new node will be the first node 
                #because new node reference goes to start 
                
        def search(self,data):
            temp=self.start
            while temp is not None:
                if temp.item == data:
                    return temp
                temp=temp.next 
            return None
        def insert_after(self,temp,data): # temp ke bad data insert karna he ,
            if temp is not None:
                n=Node(data,temp.next)
                temp.next=n
        def print_list(self):
            temp=self.start
            while temp is not None:
                print(temp.item,end=' ')
                temp=temp.next
        def delet_first(self):
            if self.start is not None:
                self.start=self.start.next 
                   
        def delet_last(self):
            if self.start is None:
                pass
            elif self.start.next is None:
                self.start=None
            else:
                temp=self.start
                while temp.next.next is not None:
                    temp=temp.next
                temp.next=None
        
        def delete_item(self,data):
            if self.start is None:
                pass
            elif self.start.next is None:
                if self.start.item==data:
                    self.start=None
            else:
                temp=self.start
                if temp.item==data:
                    self.start=temp.next
                else:
                    while temp.next is not None:
                        if temp.next.item==data:
                            temp.next=temp.next.next
                            break
                        temp=temp.next
"""        
def __iter__(self):
            return SLLIterator(self.start)                        
class SLLIterator:
    def __init__(self,start):
             self.current=start
    def __iter__(self):
        return self
    def __next__(self):
        if not self.current:
            raise StopIteration
        data=self.current.item
        self.current=self.current.next
        return data   
                        
# driver code (chacking that code is runing )
mylist=SLL()    
mylist.insert_at_start(20)
mylist.insert_at_start(10)
mylist.insert_at_start(30)
mylist.print_list()
print("////////")
# mylist.insert_at_start(50)
mylist.insert_after(mylist.search(10),25)
print("////////")
mylist.print_list()
print("////////")
mylist.delete_item(30)
print("////////")
mylist.search(10)
print("////////")
mylist.print_list()
for x in mylist: #if you want to make the class iterable then you need to create the new class for make it iterable i.e you need to create 1st iterator to make class iterable
    # TypeError:'SLL' object is not iterable
    print(x,end=' ')   
print()
"""           
    