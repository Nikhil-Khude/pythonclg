def binary_search(arr,target):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2

        if arr[mid]==target:
            print("Number Found",arr[mid])
            return
        elif arr[mid]<target:
            low=mid+1
        else:
            high=mid-1

    print("Not Found")
numbers=list(map(int,input("Enter Your Number For List:-").split()))
target=int(input("Enter Your Number:-"))

binary_search(numbers,target)