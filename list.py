my_list=[1,2,3,'Python','World']

print(my_list[2]) # accessing values using index in list

# Update the value
my_list[2]=34
print(my_list)

# update multiple values in list together using slicing

my_list[0:2]="Hello",22,39
print(my_list)

my_list2=[9,8,7]

#concate two list
result=my_list+my_list2
print(result)


# repeat any string
str='abc'
print(str*3)

result=[1,2,3,4,['a','b','c',[23,34,45]]]
print(result)
print(result[4][3][2]) # this is how to acess multiple list

# if we give range in any list it will give us range but if we add multiple elemnt 
#it will not gve us range to solve this issue
# first write range in list constructor and then add another elemnt using +
# in [] in this way it will give us range with multiple elements
 

a=list((range(1,9)))+["Give"]
print(a)
