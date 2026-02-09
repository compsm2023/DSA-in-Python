# Implementation of tree using singly linked list
class Node:
    def __init__(self,item=None,left=None,right=None):
        self.left=left
        self.item=item
        self.right=right

class BST:
    def __init__(self,root=None):
        self.root=root  

    def is_empty(self):
        return self.root==None
    
    def insertion(self,data):
        if self.is_empty():
            n=Node(data)
            self.root=n
            return self.root.item     
    def traversing(self,data):
        temp=self.root
        while temp is not None:
            if temp.item == data:
                return temp
            else:
                while True:
                    temp1=temp.left
                    temp2=temp.right
                    if temp1.item==data:
                        return temp1
                    elif temp2.item==data:
                        return temp2
                    temp1=temp1.left
                    temp2=temp2.right



    def InsertLeft(self,temp,data):
        if not self.is_empty():
            n1=Node(data)
            temp=self.root
            temp.left=n1
            return temp.left.item
        else:
            raise IndexError("root is empty")
       

b=BST()
print(b.insertion(20))
print(b.InsertLeft(10))
print(b.InsertLeft(30))


            
