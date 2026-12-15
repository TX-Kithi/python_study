fruits={'Apple', 'Mango', 'lemon', 'Banana', 'Oranges'}
#print(fruits)
#print(type(fruits))

#add==>adds only one
fruits.add('cherry')
#print(fruits)

#update==>adds multiple values
fruits.update(['grapes', 'kiwi', 'watermelon'])
#print(fruits)

#remove==>removes the specified item
fruits.remove('lemon')
#print(fruits)

#discard==>removes the specified item if present
fruits.discard('Banana')
#print(fruits)

#clear==>removes all the items from the set
fruits.clear()
#print(fruits)


days={"monday","tuesday","wednesday","thursday", "friday","saturday","sunday","sunday","sunday","sunday"}
print(days)

days.remove("friday")
days.remove("sunday")
print(days)

days.update(["friday","sunday"])
print(days)