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

print("\nHere is the original list again:")
print(cars)

####Retry. REMINDER TO SAVE!!!!

####Printing a List in Reverse Order pp44
cars = ['bmw', 'audi', 'toyota', 'subaru']
print(cars)

cars.reverse() ##Reverses the order of the list
print(cars)
len(cars) ###len() counts the number of items in a list.
print(len(cars))

###Try it yo-self pp 45
##3-8 Seeing Da World
###3-8A, 3-8B
locations = ['Traverse City', 'Petoskey', 'Charlevoix', 'Rosebush', 'Quaky Town']
print(locations)
###3-8C, 3-8D
print(f'Problem 3.8 C/D: {sorted(locations)}') ###uses sorted() to print list in alphabetical order without modifying the actual list
###3-8E
print(f'Problem 3.8 E: {sorted(locations, reverse=True)}')
print(f' Original Locations (3-8 F): {locations}')
###3-8G USING REVERSE()!!!!
locations.reverse()
print(locations)
locations.reverse()
print(f' 3-8H (After two reverses): {locations}')
####3-8I, using sort() to change list so it's stored in alphabetical order
locations.sort()
print(f'3-8 I: {locations}')
locations.sort(reverse=True)
print(f'3-8 J: {locations}')

### 3-9.Dinner GUESTS pp45
Guest_list = ['Starqueesha', 'Bon Bon', 'Jayquillin', 'Jemina', 'Shanaynay', 'Shanequa', 'Frodo', 'Gwendolynn']
print(Guest_list)
len(Guest_list)
print(f'3-9: {len(Guest_list)} Homies')

####3-10. EvErY Function CHAPTER ekwa-nsiing
Rivers = ['Chippewa', 'Bear', 'Pine', 'Manistee', 'pizza']
print(f'The original list of riverse with one funny one: {Rivers}')
print(f'My favorite river is {Rivers[1]} River, located in Petoskey, MI.') ###Accessing Rivers from the list (pp34)
print(f'If there was a Pizza River, {Rivers[4].title()} would be capitalized, but it is not a real river.') ###pp34
print(f'{Rivers[-1].title()} exists, it does not always need to be capatalized, but it is not a real river, that we know of. But this line was invented for the Rivers[-1] case') ###pp34
###Modifying Elements in a list pp36
Rivers[4] = 'Cheboygan'
print(Rivers)
Rivers = ['Chippewa', 'Bear', 'Pine', 'Manistee', 'pizza']
Rivers.append('Cheboygan') ###used .append() on pp 37
print(Rivers)
Rivers = []
Rivers.append('Nile')
Rivers.append('Spaghetti')
Rivers.append('Chocolate')
print(f'Build a river list for funsies:\n{Rivers})')
Rivers.insert(0, 'Salad Bar') ###Used insert to add stuff into build a list
print(Rivers)
del Rivers[0]
print(f'New list of niibina ziibi:\n{Rivers}')
popped_rivers = Rivers.pop()
print(Rivers)
print(f'Popping them rivers:\n {popped_rivers}')
Rivers.insert(0, 'chikorita')
print(f'Added something extra: {Rivers}')
number_one = Rivers.pop(0) ###Popped out Chikorita with an index location.
print(number_one.title())
print(f' If I were a pokemon trainer in the Jhoto region I would select {number_one.title()} as my starter pokemon.')
print(Rivers)
Rivers.remove('Spaghetti') ###Removed Spaghetti from the list using .remove()
print(Rivers)
Rivers = ['Chippewa', 'Bear', 'Pine', 'Manistee', 'pizza']
print(f'Original Rivers List: {Rivers}')
Not_a_River = 'pizza'
Rivers.remove(Not_a_River)  
print(Rivers)
print(f'Let it be known that there is not a {Not_a_River.title()} River, but it is a funny name for a river. I would not want to swim in it though.')
Rivers.sort() ###Organizes A to Z
print(f'Rivers from A to Z:\n\t{Rivers}')
Rivers.sort(reverse=True) ###Organizes Z to A
print(f'Rivers from Z to A:\n\t{Rivers}')
Rivers = ['Chippewa', 'Bear', 'Pine', 'Manistee', 'pizza']
print(f'Here is the original list of rivers AGAIN:\n\t{Rivers}')
Rivers_AtoZ = sorted(Rivers)
print(f'Here is the sorted list:\n\t{Rivers_AtoZ}') ###Here sorted() sorts A to Z
print("\nHere is the original list again:")
print(f'\t{Rivers}')
####Printing a List in Reverse Order pp44
Rivers.reverse()
print(f'Using the reverse command (pp44): {Rivers}')
len(Rivers)
print(f'The amount of rivers i.e. the length of rivers list (Using len()): {len(Rivers)}')

###pp46 Avoiding Index Errors When Working with Lists
### this will also be the Try it Yourself case on pp47 (Intentional Error)
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles[-1]) ###This will give an index error because there is no position 3 in the list. The list only has positions 0, 1, and 2.
###To fix the Index error, and you thought there were four positions use [-1]
