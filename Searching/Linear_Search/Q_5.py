def linear_search(nums,n):
    for i in range(len(nums)):
        if nums[i]==n:
            print("Number Found",nums[i])
            print("At Index",i)
            return
    print("Number Not Found")
nums=list(map(int,input("Enter Your number For List:-").split()))
n=int(input("Enter Your Number:-")) 

linear_search(nums,n)
