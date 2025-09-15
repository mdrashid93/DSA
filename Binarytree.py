# class BinarySearchTreeNode:
#     def __init__(self,data):
#         self.data=data
#         self.left=None
#         self.right=None
        
#     def add_child(self,data):
#         if self.data==data:
#             return #node already  exists
#         if data<self.data:
#             if self.left:
#             #insert into left subtree
#                  self.left.add_child(data)
#             else:
#                  self.left=BinarySearchTreeNode(data)
#         else:
#             if self.right:
#                 #insert into right subtree
#                 self.right.add_child(data)
#             else:
#                 self.right=BinarySearchTreeNode(data)

#     def in_order_traversal(self):
#             elements=[]
#             #visit left subtree
#             if self.left:
#                 elements+=self.left.in_order_traversal()
#                 # elements+=left_elements
#             elements.append()(self.data)
#             #visit right subtree
#             if self.right:
#                 elements+=self.right.in_order_traversal()
#             return elements
        
#     def serrch(self,val):
#             if self.data==val:
#                 return True
#             if val<self.data:
#                 if self.left:
#                     return self.left.search(val)
#             else:
#                 return False
            
#             if val>self.data:
#                 if self.right:
#                     return self.right.search(val)
#             else:
#                 return False
#     def build_tree(elements):
#         print("building tree with",elements)
#         root=BinarySearchTreeNode(elements[0])
#         for i in range(1,len(elements)):
#             root.add_child(elements[i])
#         return
        

# if __name__=="__main__":
#     root=BinarySearchTreeNode(5)#
#     root.add_child(2)
#     root.add_child(9)
    
#     # numbers=[17,4,1,20,9,23,18,34]#
#     # root=build_tree(numbers)
#     # pass

#     numbers=[17,4,1,20,9,23,18,34]
#     root=build_tree(numbers)
#     print(root.search(23))#23 true
#     print(root.search(54764))#false
#     pass


def cal_sum(a,b):
    sum=a+b
    return sum
    
a=cal_sum(10,20)
print(a)

# def m():
#     a=10
#     b=20
#     if a<b:
#         return m
# c=m(a,b)
# print(c)
    
# def sum():
#     a=10
#     b=5
#     if a>b:
#         print f"{a}{b}"
#     return sum
# z=sum()
# print(z)

# def a():
#     print ("abcd")
# a()
    
# def avg():
#     a=20+40+60
#     b=a/3
#     return b
# avg()

 
# def pod():
#     print(2*4)
# pod() 

# def pod(a,n):
#     print(a*n)
#     return a*n
# pod(3,5)

# waf print the len of list(list is the parameter)
# def lis():
#     a=[10,20,30,4,6]
#     b=len(a)
#     return b
# d=lis()
# print(d)

# def lis(a=[10,20,30,4,6]):
#     b=len(a)
#     return (b)
# d=lis()
# print(d)

 
# def li(list):
#     list=["md","od","bd"]
#     c=len(list)
#     return c
# b=li(list)
# print(b)

a=["mango","apple","guava","grapes","orage","dragon","banana"]
# def fruits(list):
#     for i in list:
#         print(i,end=" ")
# fruits(a)


# x=[]
# def a(lst):
#     for i in lst:
#         if lst[i]==len(lst-1):
#             x.append(lst[i])
#     return i
# a=a(a)
# print(a)

# waf to find the factorial of n(n in parameter)
# def fact(n):
#     # n=5*4*3*2*1
#     for i in n:
#         n=len(n*n)-1
#         return a
# v=fact(5)
# print(v)
# n=5
# fact=1
# for i in range(1,n+1):
#     fact*=i
#     print(fact)

# v=1
# def fact(n):
#     for i in range(i,n+1):
#         i*=v
#         print(v) 
# fact(5)   

# def __next__(self):
#   x = self.a
#   self.a += 1
#   return x
# d=__next__(5)

# def facto(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#         #print(fact)
#     print(fact) 
# facto(5)

#convert usd to indian rupees
# def converter(usd_val):
#     ind=usd_val*88
#     print(ind)
# converter(2)

# def con(u):
#     i=u*83
#     return i
# v=con(5)
# print(v)


# def show(n):
#     if (n==0):
#         return
#     print(n)
#     show(n-1)
# show(5)

# def fact(n):
#     if (n==1 or n==0):
#         return 1
#     return fact(n-1)*n
# print(fact(6))

# def cal_sum(n):
#     if (n==0):
#         return 0
#     return cal_sum(n-1)+n
# s=cal_sum(5)
# print(s)

# def print_list(list,idx=0):
#     if (idx==len(list)): 
#         return
#     print(list[idx])
#     print_list(list,idx+1)
# fui=["m","l","a"]
# print_list(fui)
def add(*args):
    fruits = {'apple', 'banana', 'cherry'}
    fruits.add('orange') 
    print(fruits)
add()