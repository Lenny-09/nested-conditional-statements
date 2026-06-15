print('select your ride:')
print('1.bike')
print('2.car')
choice=int(input('enter your choice:'))
if(choice==1):
    print('what type of bike?')
    print('1.mountain bike')
    print('2.E-bikes')
    choice2=int(input('enter your choice:'))
    if choice2==1:
        print('you choose the mountain bike')
    else:
        print('you choose E-bike')
elif(choice==2):
    print('what type of car?')
    print('1.SUV')
    print('2.Lamborghini')
    choice2=int(input('enter your choice:'))
    if choice2==1:
        print('you choose the SUV')
    else:
        print('you choose Lamborghini')
