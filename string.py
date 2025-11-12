motors = ["Lexus","Tayota", "Camry", "Benz"]
motors.sort(reverse=True)
print(motors)

# append list
motors = []
motors.append('LEXUS')
motors.append('CAMRY')
motors.append('GLK')
motors.append('BMW')
motors.append('TAYOTA')
print(motors)

# Remove list
fruits = ["apple","apple","banana", "cherry"]
fruits.pop(3)
fruits.remove('apple')
print(fruits)

# the pop() list it remove specifield index
fruits = ["apple","apple","banana", "orange"]
fruits.pop(1)
print(fruits)

#range make you string to be in vertical while len count all the number that is in variable
friuts = ["apple","apple","banana", "orange"]
for friut in range (len(friuts)):
    print(friuts[friut])

