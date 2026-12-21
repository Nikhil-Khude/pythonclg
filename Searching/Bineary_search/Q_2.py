def binary_search(arr,target):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2

        if arr[mid]==target:
            print("Number Founded",arr[mid])
            return
        elif arr[mid]<target:
            low=mid+1
        else:
            high=mid-1

    print("Number Not Found")

numbers=[1,2,3,4,5,6,7,8,9]
binary_search(numbers,6)
            