# python dictionary
person ={
    "Firstname": "John" ,
    "Lastname" :"Doe" ,
    "Age"      : 22 ,
    "favorite color":["blue","green"] ,
    "salary":44000,
}
print(person)

# accessing key value
print(person["Firstname"])
print(person["Lastname"])

# update key value pairs
person["Age"] =34
print(person)
person["Firstname"] = "Fabian"
print(person)
person["Lastname"] = "Amboso"
print(person)

# adding a new key value pair
person["passport"] = "bhh000mh4"
print(person)

# delete the salary
del person["salary"]
print(person)


