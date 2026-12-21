def linear_search(num,n):
    for i in range(len(num)):
        if num[i]==n:
            print("Number Found:-",num[i])
            print("Index Of Number",i)
            return
        
    print("Number Not Found")
num=[1,2,3,4,5,6,7,8,9]
n=int(input("Enter Your Number:-"))

linear_search(num,n)