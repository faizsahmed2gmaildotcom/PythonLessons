favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python'
}

# <dict>.items() is a list of (<key>, <value>) tuples
for k_v in favorite_languages.items():
    key = k_v[0]
    val = k_v[1]
    print("key: " + key + " | value: " + val)

print()
# Loop through key-value pairs: for <key>, <val> in <dict>.items()
for key, val in favorite_languages.items():
    print("key: " + key + " | value: " + val)

print()
# Loop through only keys: for <key> in <dict>.keys()
for key in favorite_languages.keys():
    print("key: " + key)

print()
# Loop through only values: for <val> in <dict>.values()
print("All the favorite languages are:")
for val in set(favorite_languages.values()):  # Use set(<iter>) to get rid of dupes
    print(val.title())
