a = int(input('enter your lucky number'))


match a:
    case 1:
        print('wou won a car')
    case 5:
        print('fuck you')
    case 7:
        print('you won $3')
    case _:
        print('better luck next time')