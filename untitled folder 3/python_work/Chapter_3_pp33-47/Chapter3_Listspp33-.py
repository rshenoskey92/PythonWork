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

###Modifying Elements in a list
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles) ###NORMAL LIST 

motorcycles[0] = 'ducati' ####This replaces honda with a ducati
print(motorcycles)

###ADDING ELEMENTS TO A LIST: Appending Elements to the end of a list pp37
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles) ###NORMAL LIST 
motorcycles.append('ducati') ###.append added a brand to the list.
message = "motorcycle added to end using .append('s.t.'):"
print(f'{message} {motorcycles}')

#Using Append to make lists => Puts users in control to make lists
engineering_types = []
engineering_types.append('Electrical Engineering (EE)')
engineering_types.append('Mechanical Engineering (ME)')
engineering_types.append('Civil Engineering (CE)')
engineering_types.append('Chemical Engineering (ChE)')
message_b = "Engineering Types List Made with .append('Engineering Field'):"
print(f'{message_b} {engineering_types}')

###Inserting Elements into a list
Pizza_Toppings = ['Peperoni', 'Sausage', 'Ham', 'Green Pepper']
print(f'Pizza Toppings (Before Customer Adds or Removes): {Pizza_Toppings}')
Pizza_Toppings.insert(0, 'Pineapple') ###THE 0 (ZERO) Indicates Position in the list
print(Pizza_Toppings)
Little_Message = "(After Customer Adds or Removes a Topping using.insert('#', 'something'))"
print(f'Pizza Toppings {Little_Message}: {Pizza_Toppings}')

###Removing Elements from a List pp38
####Removing an Item Using the del Statement
Drum_Groups = ['TBZ', 'MNX', 'UTP', 'Warpaint', 'Eastern Meds']
print(f'Contest Drums: {Drum_Groups}')

del Drum_Groups[2]
Drum_Groups.append('Wind Eagle')
print(f'Finals Contestants: {Drum_Groups}, Sadly, UTP will be going home broke, somehow Wind Eagle was appended.')

####Removing an Item Using the pop() Method on pp39
Favorite_Colors = ['Miskwaa (Red)', 'Ozaawaa (Yellow)', 'Zhaawshkwaa (Green)']
print(Favorite_Colors)
popped_Favorite_Colors = Favorite_Colors.pop() ##See what happened when pop was applied to the variable. 

print(f'Colors in Odawa: {Favorite_Colors} \n Popping the Color in Odawa: {popped_Favorite_Colors}')
##You can Pop in different locations, default is the last
my_first = Favorite_Colors.pop(1)
print(f'The first color I ever remember learning in the language was {my_first} from my little cousin. :)')

###Removing an Item by Value pp40
Drum_Groups = ['Northern Cree', 'Bear Creek', 'Black Bear']
print(f'Champion Drum Groups: {Drum_Groups}')
Drum_Groups.remove('Black Bear')
print(f'Champion of Champions before 2010: {Drum_Groups}')

Drum_Groups = ['Northern Cree', 'Bear Creek', 'Black Bear', 'The Boyz']
print(Drum_Groups)
winging_it = 'Black Bear'
Drum_Groups.remove(winging_it) ###Assigned a member of the list a variable then used it with the .remove() command. 
print(Drum_Groups)
print(f'\n\t I enjoy all of these contemporary drum groups however {winging_it} is up and coming.')

###Try it yourself 3-4 on pp 41.
###3-4 Guest List
Guest_list = ['Starqueesha', 'Bon Bon', 'Jayquillin']
GuestA = Guest_list[0]
GuestB = Guest_list[1]
GuestC = Guest_list[2]
messageA = f'Dear {GuestA}, you are invited to a dinner at my humble aboad.'
messageB = f'Dear {GuestB}, you are invited to a dinner at my humble aboad.'
messageC = f'Dear {GuestC}, you are invited to a dinner at my humble aboad.'
print(f'{messageA}\n{messageB}\n{messageC}')
##3.5 Changing Guest List
print(f'Unfortunately, {GuestB} cannot make the event tonight.')
Guest_list = ['Starqueesha', 'Bon Bon', 'Jayquillin']
Guest_list.insert(1, 'Jemina')
messageD = f'Dear {Guest_list[1]} you are invited to a dinner at my humble aboad.'
print(f'{messageA}\n{messageD}\n{messageC}')
###3.6 MORE GUESTS
print('We found a bigger table! Invites coming to three extra special foodies.')
Guest_list.insert(0, 'Shanaynay')
Guest_list.insert(1, 'Shanequa')
Guest_list.insert(2, 'Frodo')
Guest_list.append('Gwendolynn')
messageE = f'Dear {Guest_list[0]}, you are invited to a dinner at a bigger table.'
messageA1 = f'Dear {Guest_list[1]}, you are invited to a dinner at a bigger table.'
messageB1 = f'Dear {Guest_list[2]}, you are invited to second dinner at a bigger table.'
messageC1 = f'Dear {Guest_list[3]}, you are invited to a dinner at a bigger table.'
messageD1 = f'Dear {Guest_list[6]}, you are invited to a dinner at a bigger table.'
messageF = f'Fear {Guest_list[7]}, you are invited to a dinner at a bigger table.'
print(f'{messageE}\n{messageA1}\n{messageB1}\n{messageC1}\n{messageD1}\n{messageF}')
print(f' The Guest List has changed: {Guest_list}')
####3.7Shrinking Guest List
print('I am so sorry, I can only invite two people to fart at my table.')
Guest1 = Guest_list.pop(0)
print(f'You have to go home {Guest1}, I do not have enough money for you.')
print(Guest_list)
Guest2 = Guest_list.pop(2)
print(Guest_list)
Guest3A = Guest_list.pop(1)
print(f'My dearest {Guest2} and {Guest3A}, unfortunately you have to wait in the Shire because you have to wear shoes.')
print(Guest_list)
Guest3 = Guest_list.pop(3)
GuestFIX = Guest_list.pop(2)
print(f'I am sorry honey, but {Guest3} has gots to go!!')
Guest6 = Guest_list.pop(-1)
print(f'GTHO {Guest6}!')
print(Guest_list)
messageA1A = f'Dear {Guest_list[1]}, come chill at my table.'
messageA1B = f'Dear {Guest_list[0]}, come chill at my table.'
print(f'{messageA1}\n{messageA1B}')
print(Guest_list)
del Guest_list[0]
print(Guest_list)
del Guest_list[0] ###notice line by line the list changes with every command. 
print(Guest_list)

####The sort Method pp43
dogs = ['waywahs', 'missy', 'rosco', 'daisy']
dogs.sort() ####.sort() sorts A-Z
print(dogs)
dogs.sort(reverse=True)
print(dogs)

###Sorting a List Temporarily with the sorted() function pp43
cars = ['bmw', 'audi', 'toyota', 'subaru']

print("Here is the original list:")
print(cars)

print("\nHere is the sorted list")
print(sorted(cars)) ###Here sorted() sorts A to Z

print("Here is the original list again:")
print(cars)

