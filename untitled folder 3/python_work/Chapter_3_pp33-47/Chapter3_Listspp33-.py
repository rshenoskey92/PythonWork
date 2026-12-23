###Chapter 3, List=collection of items in a particular order.
 ###Square Brackets, pp34
bicycles = ['trek', 'huffy', 'redline', 'specialized'] ###Position [0,1,2,3]
print(bicycles)

##Accessing Elements in a list
print(bicycles[0])
print(bicycles[0].title()) #Capatalize trek
print(bicycles[1])
print(bicycles[-1]) ###Goes back to specialized ie Position [0, 1, 2, -1]

##Using Individual Names from a list pp35
message = f'My first biimskowebshkigan was a {bicycles[1].title()}.'
print(message)

####Try it yourself (3-1 to 3-3)
##3.1
names = ['harry', 'hermione', 'ron', 'voldermort', 'albus']
messageA = f'{names[0].title()}\n{names[1].title()}\n{names[2].title()}\n{names[-1].title()}\n{names[-2].title()}'
print(messageA)
##3.2 Greetings
messageB = f'To {names[0].title()}, congratulations on making it to Hogwarts!\nTo {names[1].title()}, congratulations on making it to Hogwarts!\nTo {names[2].title()}, congratulations on making it to Hogwarts!\nTo {names[4].title()}, congratulations on making it to Hogwarts!\nTo {names[-2].title()}, do not come to Hogwarts!'
print(messageB)