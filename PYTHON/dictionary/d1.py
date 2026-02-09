# creating dictionary using  dict() Constructor
person= dict(name="vicky",age=90,city="o")
print(person)

# nested dictionary
students={
    "101":{"name":"vicky","marks":88},
    "102":{"name":"Aniket","marks":88}
}
print(students["101"]["name"])
# ////////////////////////////////////////////////////////////
# Loop Through Keys and Values

car={"brand":"Toyota","model":"innova","year":2022}
for key in car:
    print(key , ":", car[key])
    
# ////////////////////////////////////////////////////////////

# Using get() with Default Value 
data={"user":"admin"}
print(data.get("password"," the passward is Not set"))

# data.get("password", "Not set")
# You're trying to get the value for the key 
# "password", but "password" is not present 
# in the dictionary.
# .get() method safely checks for a key in the dictionary.
# If the key exists, it returns its value.
# If the key doesn't exist, 
# it returns the default value (here, "Not set").

# ////////////////////////////////////////////////////////////
# Merge Two Dictionaries
a= {"x":1,"y":2}
b={
    "y":9, # updated
    "z":6  # added
}
a.update(b)
print(a)

#  a.update(b)
# The .update() 
# method takes all key-value pairs from b and
# adds or updates them in a.
# Key "y" already exists in a with value 2
# Key "y" in b has value 9, so it overwrites the value in a
# Key "z" is new, so it's added.

# ////////////////////////////////////////////////////////////

# Dictionary Comprehension {{"✅ What Is Dictionary Comprehension?
# It’s a short and clean way to create dictionaries in one line using a loop."}}
squares ={x:x**2 for x in range(1,6)}
for key in squares:
    print(key , ":", squares[key])


# basic syntax for dictionary comprehension
# {key: value for item in iterable}



# 7) Count frequency of elements
text="hello world"
freq={}
for char in text:
    freq[char]=freq.get(char,0)+1
print(freq)