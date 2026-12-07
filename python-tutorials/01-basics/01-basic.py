a = [4, 5, 2, 1, 10]

b = sorted(a)

print(a)
print(b)

a.sort()

print(a)


a.sort(reverse=True)

print(a)


users = [
    {"name": "GH", "age": 25},
    {"name": "Aditya", "age": 18},
    {"name": "Shahbaz", "age": 30},
    {"name": "Parth", "age": 21}
]

users = sorted(users, key=lambda a: a["name"])
print(users)

usernames = [
    "GH",
    "Aditya",
    "Shahbaz",
    "Parth"
]

usernames = sorted(usernames, key=len, reverse=True)
print(usernames)
