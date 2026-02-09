def BinarySearch(target,arr):
    
    low=0
    high=len(arr)-1
    while low <= high:
        mid=(low + high)//2
        if arr[mid]==target:
            return mid
            # "return arr.index(target)" we not use  this because:
            # Scans the list again → O(n) 
            # Breaks the purpose of binary search (O(log n))
            # You already know the position → it is mid
        elif arr[mid]>target: # accessing the smaller element than mid 
            high=mid-1

            
        else:
            low=mid+1
    return None

print(BinarySearch(12,[2,5,8,12,16,23,38,56,72,91]))



            




