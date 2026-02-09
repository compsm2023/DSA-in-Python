def merge_sort(arr):
    if len(arr)<=1:
        return arr
    else:
        mid=len(arr)//2
        left_arr=arr[:mid]
        right_arr=arr[mid:]

        merge_sort(left_arr)
        merge_sort(right_arr)

        i=0 # left_arr index
        j=0 # right_arr index
        k=0 # merge array index
    
        while i < len(left_arr) and j < len(right_arr):
            if left_arr[i] < right_arr[j]:
                arr[k]=left_arr[i]
                i+=1
            else:
                arr[k]=right_arr[j]
                j+=1
            k+=1
        while i<len(left_arr):
            arr[k]=left_arr[i]
            i+=1
            k+=1
        while j<len(right_arr):
            arr[k]=right_arr[j]
            j+=1
            k+=1

mylist=[21,32,32,65,77,45,12,90,43]   
merge_sort(mylist)   
print(mylist)  
