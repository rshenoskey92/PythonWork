###Chapter 4: Working with lists page 49 - ?
####Using for loops
print(f'\n\nCHAPTER FOUR!! EKWA-NIIWING pp49-70\n\n')
magicians = ['Harry', 'Lily', 'Dumbledore', 'Ron']
print(magicians)

for magician in magicians:
    print(f' The first list on pp50: {magician}')
  
###pp51 Doing More Work Within a for Loop
table_games = ['blackjack', 'craps', 'carnival games', 'roulette', 'poker']
print(f'New list: {table_games}')

for table_game in table_games:
    print(f'Did you win on {table_game.title()}?')
    print(f'Well, thanks for playing {table_game.title()}, better luck next time bud.\n') ####notice that the next line is indented and every individual message is a crap load of information...
