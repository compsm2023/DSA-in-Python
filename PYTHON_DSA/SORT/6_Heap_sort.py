# Implementing the Heap and Heap sort algorithm

class Heap:
    def __init__(self):
        self.heap_list=[]

    def create_heap(self,list1):
        for e in list1:
            self.insert(e)

    def insert(self,e):
        index=len(self.heap_list)
        parentIndex=(index-1)//2
        while index>0 and self.heap_list[parentIndex]<=e:
            if index==len(self.heap_list):
                self.heap_list.append(self.heap_list[parentIndex])
            else:
                self.heap_list[index]=self.heap_list[parentIndex]
            index=parentIndex
            parentIndex=(index-1)//2
        if index==len(self.heap_list):
            self.heap_list.append(e)
        else:
            self.heap_list[index]=e

    def top(self):
        if len(self.heap_list)==0:
            raise EmptyHeapException()
        return self.heap_list[0]
    
    def delete(self):
        if len(self.heap_list)==0:
            raise EmptyHeapException()
        if len(self.heap_list)==1:
            return self.heap_list.pop()
        max_value=self.heap_list[0]
        temp=self.heap_list.pop()
        index=0
        leftChildIndex=2*index+1
        rightChildIndex=2*index+2
        while leftChildIndex<len(self.heap_list):
            if rightChildIndex<len(self.heap_list):
                if self.heap_list[leftChildIndex]>self.heap_list[rightChildIndex]:
                    if self.heap_list[leftChildIndex]>temp:
                        self.heap_list[index]=self.heap_list[leftChildIndex]
                        index=leftChildIndex
                    else:
                        break
                else:
                    if self.heap_list[rightChildIndex]>temp:
                        self.heap_list[index]=self.heap_list[rightChildIndex]
                        index=rightChildIndex
                    else:
                        break
            else:
                # No right child
                if self.heap_list[leftChildIndex]>temp:
                    self.heap_list[index]=self.heap_list[leftChildIndex]
                    index=leftChildIndex
                else:
                    break
            leftChildIndex=2*index+1
            rightChildIndex=2*index+2
        self.heap_list[index]=temp
        return max_value
    
    def HeapSort(self,list1):
        self.create_heap(list1)
        list2=[]
        try:
            while True:
                list2.insert(0,self.delete())

        except EmptyHeapException:
            pass
        return  list2
      
class EmptyHeapException(Exception):
    def __init__(self,msg="Empty Heap"):
        self.msg=msg
    def __str__(self):
        return self.msg

list1=[23,31,45,22,11,21,12,54,90,45]
h=Heap()
list1=h.HeapSort(list1)
print(list1)