# #access one field 
# print(profile["name"])   # John Pork
# print(profile["age"])    # 23
# print(profile["gender"]) # male

# #modify a field 
# profile["age"] = 24


profile = {
    "name": "John Pork",
    "age": 23,
    "gender": "male"
}

# using .get()
print(profile.get("gender"))



# profile = {
#     "name": "John Pork",
#     "age": 23,
#     "city": "singapore"
# }

# print("My profile:", profile )

# print("Third value in the dictionary:", profile.get["city"])


profile = {
    "name": "John Pork",
    "age": 23,
    "gender": "male"
}

profile["Height"] = 1.86
print(profile)

del profile['gender']
print(profile)

profile["name"] = "John Cena"
print(profile)