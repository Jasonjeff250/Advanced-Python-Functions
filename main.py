#map function
def square(x):
    return x*x
#ask the user to enter a list
user_list=input("Enter numbers separated by space:")
#convert the input into a list
numbers=list(map(int,user_list.split()))
#apply the function on the list
squared_list=list(map(square,numbers))
#display the result
print("Original List:",numbers)
print("Squared List:",squared_list)