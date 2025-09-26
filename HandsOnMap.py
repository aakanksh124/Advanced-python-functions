list1 = [23,45,66,45]
list2 = [78,23,45,16]

list3 = list(map(lambda x,y :x+y,list1,list2))
print("The addition of 2 lists is: ")
print(list3)

def sqr(x):
    return x**2
print("The square of the list: ")
square_list = list(map(sqr,[12,34,56,58]))
print(square_list)