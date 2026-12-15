# my_ds = [23, “Jane”, (560), [“Lesson”, “Maths”, {“currency” : “KES”}], 987, (76,”John”)]
# 1. Print KES
# 2. Print 560
# 3. Print Maths
# 4. In the dictionary with the key currency, add another key “amount” with value 90
# 5. Reverse 987 to 789 without using an inbuilt -method or Assigning 789 manually.
#      Hint: Strings can be reversed using [::]
# 6. Change the name “John” to “Jane” .

my_ds=[23, "Jane", (560), ["Lesson", "Maths", {"currency": "KES"}], 987, (76, "John")]
print(type(my_ds)) 

#print KES
print(my_ds[3][2]["currency"])

#print 560
print(my_ds[2])

#print Maths
print(my_ds[3][1])

#In the dictionary with the key currency, add another key “amount” with value 90
my_ds[3][2]['amount']=90
print(my_ds)

#Reverse 987 to 789 without using an inbuilt -method or Assigning 789 manually.
str(my_ds[4])
print(type(str(my_ds[4])))
print(str(my_ds[4])[::-1])

#Change the name “John” to “Jane”
my_ds[5]= (76, "Jane")
print(my_ds)