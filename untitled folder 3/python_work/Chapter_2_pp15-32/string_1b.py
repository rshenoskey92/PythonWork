favorite_language = 'python '
print(favorite_language)

favorite_language = favorite_language.rstrip()
print(favorite_language) ###so .rstip() prefix will fix any excess spaces on the RIGHT HAND SIDE in line 1 it was 'python '. Not 'python '...

favorite_language = ' python ' 
favorite_language = favorite_language.rstrip()
favorite_language = favorite_language.lstrip()
favorite_language = favorite_language.strip() ###Straightens it right up.
print(favorite_language)

####Removing Prefixes pp23
nostarch_url = 'https://nostarch.com/'
simple_url = nostarch_url.removeprefix('https://')
print(simple_url) #### The prefix 'https://' has been removed.... exciting... lol

#####Adding Syntax errors with strings pp24
message = "One of Python's strengths is its diverse community"
print(message)

message = 'One of Python's strengths is its diverse community'
print(message)
