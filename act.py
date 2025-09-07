list1=[1,2,3]
list2=[4,5,6]
result=map(lambda x,y:x+y,list1,list2)
print("result =",list (result))

num=[1,2,3,4,5]
def square(n):
    return n*n 
square=list(map(square,num))
print(square)