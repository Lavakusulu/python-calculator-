def add(num):
    return sum(num)
def sub(num):
    result=num[0]
    for i in num[1:]:
        result=result-i
    return result
def mul(num):
    result=num[0]
    for i in num[1:]:
        result=result*i
    return result
def div(num):
    if 0 in num[1:]:
        print("non div")
    result=num[0]
    for i in num[1:]:
        result=result/i
    return result
def rem(num):
    result=num[0]
    for i in num[1:]:
        result=result%i
    return result
def que(num):
    result=num[0]
    for i in num[1:]:
        result=result//i
    return result
    
num = list(map(float,input("Enter a number:").split()))
print("1.add")
print("2.sub")
print("3.mul")
print("4.div")
print("5.rem")
print("6.que")

op = input("Enter number:")
if op=='1':
    print("result:",add(num))
elif op=='2':
    print("result:",sub(num))
elif op=='3':
    print("result:",mul(num))
elif op=='4':
    print("result:",div(num))
elif op=='5':
    print("result:",rem(num))
elif op=='6':
    print("result:",que(num))
else:
    print("none")