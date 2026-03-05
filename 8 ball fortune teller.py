import random

def ball_8_fortune(answer_number):
    if answer_number == 1:
        return 'It is certain'
    elif answer_number == 2:
        return 'It is decidedly so'
    elif answer_number == 3:
        return 'Yes'
    elif answer_number == 4:
        return 'If you believe it so then it shall happen'
    elif answer_number == 5:
        return 'Ask again later'
    elif answer_number == 6:
        return 'Concentrate and ask again'
    elif answer_number == 7:
        return 'My reply is no! But what do I know?'
    elif answer_number == 8:
        return 'Outlook... it\'s not looking good brav'
    elif answer_number == 9:
        return 'It doesnt matter what I think really, at first you don\'t succeed, try, try again. You can do it if you only believe that you can, and if you believe that you can then walk down the path!'

print("Ask me a yes or no question")
input('>')
r = random.randint(1,9)
fortune = ball_8_fortune(r)
print(fortune)