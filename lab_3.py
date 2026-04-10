my_list = [10,20,30,40,50]
print('third element is ' , my_list)
print(len(my_list))

if(len(my_list)==0):
    print('empty list')
else:
    print('not empty')

my_list[1]=200
print(my_list)
my_list.append(600)
print(my_list)
my_list.insert(2,300)
print(my_list)
my_list.remove(600)
print(my_list)
my_list.pop(0)
print(my_list)

list=[10,20,30,40,50]
print(sum(list))
print(sum(list)/len(list))
print(list[::-1])
print(min(list))


tuple = (1,2,3,4,5,6,7,8,9,10)
print(tuple[3:8])
print(tuple[::-1])

d= {'name' : 'Alice',
    'age' : 35 ,
    'city' : "Newyork"}
print(d)
d['age'] = 40
print(d)

#Q12
dict1 = {'Ten': 10, 'Twenty': 20, 'Thirty': 30} 
dict2 = {'Thirty': 30, 'Fourty': 40, 'Fifty': 50}
dict1.update(dict2)
print(dict1) 
#or
dict1 = {'Ten': 10, 'Twenty': 20, 'Thirty': 30} 
dict2 = {'Thirty': 30, 'Fourty': 40, 'Fifty': 50}
dict3 = {**dict1,**dict2}
print(dict3)
