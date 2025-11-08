age = int(input('enter your age'))

if(age>18):
    print('you can drive')
elif(age==18):
    print('you can apply for licence')
elif(age==0):
    print('hey you just born')
else:
    print('you cannot drive')

print('thank you')