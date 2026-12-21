def Linear_search(nums,n):
    i=0
    while i<len(nums):
        if nums[i]==n:
            print("Number Found",nums[i])
            print("At Index",i)
            return
        i+=1
            
        
    print("Number Not Found")
nums=list(map(int,input("Enter Your Number For List:-").split()))
n=int(input("Enter Your Number For Search:-"))

Linear_search(nums,n)