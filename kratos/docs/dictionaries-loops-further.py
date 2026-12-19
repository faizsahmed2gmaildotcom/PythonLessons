user_0 = {
    "username": "efermi",
    "first": "enrico",
    "last": "fermi"
}

# <dict>.items() is a list of (<key>, <value>) tuples
print("Keys & values (raw tuples)")
for k_v in user_0.items():
    key = k_v[0]
    val = k_v[1]
    print("key: " + key + " | value: " + val)

print()
# .items(), .keys(), .values() are all lists!
print(f"Before sort: {list(user_0.keys())}\n"
      f"After sort: {sorted(user_0.keys())}")

for sorted_key in sorted(user_0.keys()):
    print("key: " + sorted_key)
