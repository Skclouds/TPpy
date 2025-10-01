firstTuple=() #empty tuple
print('first tuple',firstTuple)

print(type(firstTuple))

secondTuple=("one","two","three")
print('second tuple',secondTuple)
print(type(secondTuple))

thirdTuple=(1,2,3,4,5)
print('third tuple',thirdTuple)
print(type(thirdTuple))

fourthTuple=(1,2,3,"one","two","three",True,False)
print('fourth tuple',fourthTuple)

fifthTuple=(secondTuple,fourthTuple)#nested tuple
print('fifth tuple',fifthTuple)

mylist=[10,20,30]
sixthTuple=tuple(mylist)
print('sixth tuple',sixthTuple)

seventhTuple=(40,)#single value tuple
print('seventh tuple',seventhTuple)

eighthTuple=(90)
print('eighth tuple',eighthTuple)
print(type(eighthTuple))

ninthTuple=tuple(range(1,11))
print('ninth tuple',ninthTuple)


myname=("kaushal")
sname=("patel")
print(myname+sname) 
