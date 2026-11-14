favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
}

# Use a for loop to print everyone's name and favorite language.
# For example: "Jen's favorite language is Python!"

for key, val in favorite_languages.items():
    print(key.title()+"'s favorite language is "+ val.title()+"!")
