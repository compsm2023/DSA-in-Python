class Node:
    def __init__(self,item=None,left=None,right=None):
        self.item=item
        self.left=left
        self.right=right

class BST:
    def __init__(self):
        self.root=None

    def insert(self,data):
        self.root=self.rinsert(self.root,data)

    def rinsert(self,root,data):
        if root is None:
            return Node(data) 
        if data < root.item:
            root.left=self.rinsert(root.left,data)
        elif data > root.item:
            root.right=self.rinsert(root.right,data)
        return root
    
    def search(self,data):
        return self.rsearch(self.root,data)
    
    def rsearch(self,root,data):
        if root is None or root.item == data:
            return root
        if data < root.item:
            return self.rsearch(root.left,data)
        else:
            return self.rsearch(root.right,data)

    def inorder(self):
        result=[]
        self.rinorder(self.root,result)
        return result
    def rinorder(self,root,result):
        if root:
            self.rinorder(root.left,result)
            result.append(root.item)
            self.rinorder(root.right,result)

    def preorder(self):
        result=[]
        self.rpreorder(self.root,result)
        return result
    def rpreorder(self,root,result):
        if root:
            result.append(root.item)
            self.rpreorder(root.left,result)
            self.rpreorder(root.right,result)
        
    def postorder(self):
        result=[]
        self.rpostorder(self.root,result)
        return result
    def rpostorder(self,root,result):
        if root:
            self.rpostorder(root.left,result)
            self.rpostorder(root.right,result)
            result.append(root.item)

    def min_value(self,temp):
        current=temp
        while current.left is not None:
            current=current.left
        return current.item
    def max_value(self,temp):
        current=temp
        while current.right is not None:
            current = current.right
        return current.item
    def delete(self,data):
        self.root=self.rdelete(self.root,data)
    def rdelete(self,root,data):
        if root is None:
            return root
        if data < root.item:
            root.left=self.rdelete(root.left,data)
        elif data > root.item:
            root.right=self.rdelete(root.right,data)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            root.item=self.min_value(root.right)
            root.right=self.rdelete(root.right,root.item)
        return root 
    
    def size(self):
        return len(self.inorder())

b=BST()

values=[50,30,20,40,70,60,80]
print("Inserting values:",values)

for v in values:
    b.insert(v)

print("\nTraversals:")
print("Inorder:",b.inorder())
print("Preorder:",b.preorder())
print("Postorder:",b.postorder())

print("\n Searching for 40")
node = b.search(40)
print("Found" if node else "Not Found")

print("\nSearching for 100:")
node = b.search(100)
print("Found" if node else "Not Found")


print("\n Minimum value in BST:",b.min_value(b.root))
print("Maximum value in BST:",b.max_value(b.root))


print("\nDeleting 20 (leaf node)")
b.delete(20)
print("Inorder after deleting 20:", b.inorder())

print("\nDeleting 30 (node with one child)")
b.delete(30)
print("Inorder after deleting 30:", b.inorder())

print("\nDeleting 50 (node with two children)")
b.delete(50)
print("Inorder after deleting 50:", b.inorder())

print("\nCurrent size of BST:", b.size())