def linear_search(array,n):
    i=0
    while i<len(array):
        if array[i]==n:
            print("Number Found",array[i])
            return
        i+=1
    print("Number Not Found")
array=[1,2,3,4,5,6]
n=int(input("Enter Your Number:-"))

linear_search(array,n)