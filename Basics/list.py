

set1={"Monday","Tuesday","Wednesday","Thursday"}
print(set1)

list1=[1,2,3,4,5,6]
print(list1)
set1.update(list1)
print(set1)

tuple1=(10,80,90,40,50,60)
print(tuple1)
set1.add(tuple1)
print(set1)

#to clear data in set without delete use 'clear'
set1.clear()

set2=(10,80,90,40,50,60)
print(sorted(set2))

x=frozenset(set1)
print(x)

