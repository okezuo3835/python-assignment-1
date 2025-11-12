fruits = ["apple", "banana", "cherry"]
print(fruits)      
fruits.clear()         #clear()	Removes all the elements from the list
print(fruits)      


#count()	Returns the number of elements with the specified value
fruits = ["apple", "banana", "cherry", "apple", "apple"]
print(fruits.count("apple"))


#extend()	Add the elements of a list (or any iterable), to the end of the current list
letters = ['A', 'B']
letters.extend('CD')
print(letters)


#index()	Returns the index of the first element with the specified value
fruits = ["apple", "banana", "cherry", "apple"]
print(fruits.index("apple"))


#insert()	Adds an element at the specified position
fruits = ["apple", "banana", "cherry"]
fruits.insert(1, "orange")
print(fruits)


#reverse()	Reverses the order of the list
fruits = ["apple", "banana", "cherry", "mango"]
fruits.reverse()
print(fruits)


#sort()	Sorts the list
numbers = [5, 2, 9, 1, 7]
numbers.sort()
print(numbers)