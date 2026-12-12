alien_0 = {'color': 'green', 'points': 5}
alien_1 = {'color': 'yellow', 'points': 10}
alien_2 = {'color': 'red', 'points': 15}
alien_3 ={'color': 'yellow', 'points': 5000}

aliens = [alien_0, alien_1, alien_2]
aliens.append(alien_3)
# Print the color of the 2nd
# alien from the "aliens" list
# print(aliens[2]["color"])

alien_color=[]

for alien in aliens:
    alien_color.append(alien["color"])
print(set(alien_color))

# 1. alien_color = ['green']
# 2. alien_color = ['green', 'yellow']
# 3. ... , 'red']
# 4. ... , 'red', 'yellow']

thirty_aliens=[]

for i in range(100):
    thirty_aliens.append(alien_3)
print(thirty_aliens)
print(len(thirty_aliens))

