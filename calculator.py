result1 = int (input('enter first number'))
result2 = int(input('enter second number'))
do_you_want = input("plus or minus or multiplication or dividing")

if do_you_want == "+":
    total = result1 + result2
    print('result =',total)
elif do_you_want == "-":
    total = result1 - result2
    print('result =',total)
elif do_you_want == "*":
    total = result1 * result2
    print("result =",total)
elif do_you_want == "/":
 if result2 != 0 :
    total = result1 / result2
    print("result =",total)
else:
    print('error operation') 
    print('please enter + ,-,*,/')
