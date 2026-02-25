#variable length arguments
'''def check(*a):
    print(a)
    print(type(a))
check()
check(2,3,4,5,6)
b=[3,4,5,6]
check(*b)
c={1,2,3}
check(*c)
d={"year":2026,"day":"fri"}
check(*d)'''

'''def check1(*a):
    d=2  #creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
check1()
check1(2,3,4,5,6)
check1(2,3,4,5,6,7,2.2,4.4)
check1(1,2,3,4,5,5,6,4.4,4.9,"sai",4+5j,"True","False")'''

#kwargs(**)
'''def Details(**a):
    print(a)
    print(type(a))
Details()
d={"idnos":[10,20,30],
   "names":["hemanth","harsha","hari"],
   "place":["vij","viz","hyd"]}
Details(**d)

def Details(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)'''

#both * and ** usage
def final(*a,**b):
    d=1 #creating a variable
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        d=d+i
        print(d)
    for i,j in b.items():
        print("key is",i)
        print("value is",j)
final()
data=(2,3,4,5,6,2.2)
final(*data)
details={"idnos":[10,20,30],
         "name":["rohith","rana","ram"],
         "place":["vij","viz","bng"]}
final(**details)
final(*data,**details)

    

