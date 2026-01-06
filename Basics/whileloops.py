#while
"""name= "I love India"
i=0
count=0
length=len(name)
while i<length:
    if name[i]=="a" or name[i]=="e":
        count=count+1
    i=i+1
print(count) """

#while and for are entry control loop


#while else stm
"""name= "I love India"
i=0
count=0
length=len(name)
while i<length:
    if name[i]=="a" or name[i]=="e":
        count=count+1
    i=i+1
else:
    print("Invalid input")
print(count)

#loop control stm break/continue/pass
name="monisha"
for i in name:
    if i=="s":
        break
    print(i)
 #s will be skiped and other will print
name="monisha"
for i in name:
    if i=="s":
        continue
    print(i) """

name="monisha"
for i in name:
    if i=="s":
        pass
    print(i)

