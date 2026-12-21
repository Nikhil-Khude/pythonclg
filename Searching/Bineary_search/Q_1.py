def binary_search(arr,target):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2

        if arr[mid]==target:
            print("Number Founded:-",arr[mid])
            return
        elif arr[mid]<target:
            low=mid+1
        else:
            high=mid-1
    print("Not Found")

numbers = [5, 9, 17, 23, 25, 45, 59, 63, 71, 89]
binary_search(numbers, 59)