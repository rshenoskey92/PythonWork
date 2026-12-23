#TryitYourself(2.3 to 2.8).py


##2.3 Personal Message
message = "Hello Eric, would you like to learn some Python today?"
print(message)

##2.4 Name Cases
variable = "person's Name"
print(variable.title())
print(variable.upper())
print(variable.lower())

#2.5 Famous Quote: ##2.6

Quote = ' "never cook bacon without a shirt on" ' ###NOTE HOW to add quotes.
First_name = "Leroy"
Last_name = "Shitbrick"
full_name = f"{First_name} {Last_name}"
message1 = f"{full_name} once wisely said,{Quote}. "
print(message1) ###2.6

print('Euler once asked if he lost his identity, "e to the what is j pi?" ') ##Quotes work fine here.  ###2.5

###2.7 Stripping Names, Cinnimon, Honey buns, destiny, 
a1 = ' Alice '
b1 = 'Petoskey'
a1 = a1.rstrip()
a1 = a1.lstrip()
a1 = a1.strip()
print(a1)
individual_info = f"name: {a1}\n\tDate of Birth: December 28th 1930\n\tLocation: {b1}\n\tClan: Bear"
print(individual_info) ###This puts an f-string to work and calling variables, pretty cool.

###2.8 File Extensions
filename = "python_notes.txt"
filename = filename.removesuffix('.txt') ###Do not forgot to add what you define as suffix in apostraphes....
print(filename)
