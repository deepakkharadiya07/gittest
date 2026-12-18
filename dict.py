'''# key must be unique otherwise it  will forget old value or give new valiue means override the values
my_dict={
    'Name':'Deepak',
    'Age':24,
    'Address':'Dewas'
    
}
print(my_dict)

# adding new key in existing dictionary
my_dict['Pass']="yes"
print(my_dict)

# delete any value in dictionary
del my_dict['Pass'] # only pass key name
print(my_dict)'''

new_dict={
    'Name':"Deepak",
    'Age':24,
    'Branch':"IT",
    'City':'Dewas'
    
}

print(new_dict)


# we use get methhod when we want to retrieve value and we can also specify 
# the deefault value so if it fail then show defult value
age=new_dict.get('Agee',"Not available")
print(age)


#if we want to retrieve only key
# list function connvert it into list
keys=new_dict.keys()
print(list(keys))



# if we want to retreie only values

value=new_dict.values()
print(value)

# if we want to keys and values both then use items

all_item=new_dict.items()
print(all_item)


# if we want to clear entire dictionay use clear

clear=new_dict.clear()
print(new_dict)


# Nested dictionary

dict1={
    'Emp1':{
        'Name':"Deepak",
        'Age':23
    },
    'Emp2':{
        'Name':"Rahul",
        'Age':25
    }
    
}
print(dict1['Emp1'])
print(dict1['Emp2'])

dict2_value=dict1.items()
print(dict2_value)

dict1_value=dict1['Emp2'].values()
print(dict1_value)

result=dict1['Emp1']
