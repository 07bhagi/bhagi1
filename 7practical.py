#Dictionary Example in Python

#creating a dictionary with your details
student = {
      "name": "Ruchita",
      "age":  20,
      "course": "BCA",
      "grades": [78, 85, 90]
  }

#Display the dictionary
print("original dictionary:")
print(student)

#Accessing values
print("\nAccessing individual items:")
print("Name:", student["name"])
print("Course:", student.get("course"))

#Listing keys, values, and items
print("\nDictionary keys:", list(student. keys() ) )
print("\nDictionary values:", list(student. values() ) )
print("\nDictionary items: (key-values pairs) :", list(student.items() ) )

#Adding or updating an items
student ["age"] = 21 #update
student ["university"] = "NMU university" #add new
print("\nDictionary after adding/updating itemd:")
print(student)

#using upadate() to merge another dictionary
additional_info = {"graduated": False, "semester": 3}
student.update (additional_info)
print("\nAfter using update():")
print(student)

#Removing items
student.pop("semester") # remove by key
print("\nAfter pop('semester'):",student)

student.popitem()  #remove the last inserted item
print("\nAfter popitem():", student)

#Iterating through dictionary
print("\nIterating through dictionary:")
for key, value in student.items():
    print(key, "=>", value)

#copying the dictionary
    student_copy = student.copy()
    print("\ncopied dictionary:")
    print(student_copy)

    #clearing all items
    student.clear()
    print("\nAfter clear():",student)

    #Deleting the dictionary
    del student
    print("\nOriginal dictionary deleted.")

    
