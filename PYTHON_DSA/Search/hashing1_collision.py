# Building the hash table ( with collision handling) by chaining method 
 

class Hashtable:
   
    def __init__(self,size):
        self.size = size
        self.table = [None for _ in range(size)]

    def insert (self,key,value):
       index = key % self.size
       if self.table[index] is None:
           self.table[index] = (key,value)
       elif self:
           raise ValueError("Hash collision at index")
       
    def search(self,key1):
        index = key1 % self.size
        if self.table[index] is not None:
            # if self.table[index].index(1)==key1:/
            if self.table[index][0] == key1:
                return self.table[index],index
            else:
                return None
        else:
            return None
        
    def delete(self,key1):
        index = key1 % self.size
        if self.table[index] is not None:
            if self.table[index][0] == key1:
                self.table[index] = None
            else:
                return "Key is invalid"
        else:
            return "No data at this key,it is already empty"
        
    def display(self):
        print(self.table)


       
ht=Hashtable(10)
ht.insert(20,"A")
ht.insert(132,"B")
ht.insert(431,"C")
ht.display()
print(ht.search(132))
ht.delete(20)
ht.display()