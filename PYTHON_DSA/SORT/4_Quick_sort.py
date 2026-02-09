def quick_sort(list1):
    if len(list1)<=1:
        return list1
    else:
        pivot=list1[0]
        lesser=[x for x in list1 if x<pivot]
        equal=[x for x in list1 if x==pivot]
        greater=[x for x in list1 if x>pivot]
        return quick_sort(lesser)+equal+quick_sort(greater)
mylist=[23,43,543,22,22,43,1,32,90,43,221]
mylist=quick_sort(mylist)
print(mylist)  