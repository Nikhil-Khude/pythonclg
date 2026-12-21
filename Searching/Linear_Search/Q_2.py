def linear_search(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            print("Number:", nums[i])
            print("Position:", i + 1)
            print("Message: Number found")
            return

    print("Message: Number not found")


nums = [10, 20, 30, 40, 50]
target = int(input("Enter a number to search: "))

linear_search(nums, target)