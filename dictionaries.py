person={
    'name': 'Stevens',
    'age': 30,
    'city': 'Nairobi',
    'id': 32884581
}

print(person)
print(type(person))

#display values===use the keys to display the values
print(person['name'])
print(person['age'])


#add new key and value
person['email'] = 'stevens@gmail.com'
person['occupation'] = 'Engineer'
print(person)

#update existing key and value
person['age'] = 56
print(person)

#delete a key and value
del person['city']
print(person)

#dictionary methods
#keys() method returns a view object that displays a list of all the keys in the dictionary
print(person.keys())

#values() method returns a view object that displays a list of all the values in the dictionary
print(person.values())

#items() method returns a view object that displays a list of a dictionary's key-value tuple
print(person.items())

#get() method returns the value of the specified key
print(person.get('name'))
