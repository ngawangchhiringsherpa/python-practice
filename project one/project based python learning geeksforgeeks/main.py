# characters = ["Ram","Johnson","Piccolo","Abdul","Ngawang"]
# #enumerate() returns sequence of (index,item) tuple
# print(list(enumerate(characters)))
# #Using enumerate() in for a loop to get its index and its items
# for index, characters in enumerate(characters):
#     print(index, characters)


# #why might you use enumerate?
# #Example: store index position of duplicate items
characters = ["kiran","kiran","ngawang","bikash","ritu","bikash","ritu" ]
characters_map={character:[] for character in set(characters)}
print(characters_map)

#use enumerate to store index for each occurence
for index,character in enumerate(characters):
    characters_map[character].append(index)
print(characters_map)

