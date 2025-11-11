 txt = 'It\'s alright.'
 print(txt) 

 txt = "This will insert one \\ (backslash)."
 print(txt) 

 txt = "Hello\nWorld!"
 print(txt)

 txt = "Hello\rWorld!"
 print(txt) 

 txt = "Hello\tWorld!"
 print(txt)

This example erases one character (backspace):
 txt = "Hello \bWorld!"
 print(txt)

A backslash followed by three integers will result in a octal value:
 txt = "\110\145\154\154\157"
 print(txt)

A backslash followed by an 'x' and a hex number represents a hex value:
 txt = "\x48\x65\x6c\x6c\x6f"
 print(txt) 

 txt = "you fed \f us when"
 print(txt)


if "expensive" not in txt:
  print("expensive not in text")

  b = "hello world"
  print(b[2:5])

  name ="hello, world"
  print(name[6:])
  
  a = "hello, world"
  print(a.strip())
  print(a.replace("h","j"))
  print(a.split(","))

  name = 'divine'
  career = 'software developer'
  nationality = 'nigeria'
  bio = name + " " + career + " " + nationality
  print(bio)

  price = 30
  txt = f"the price is {price:.3f} dollars"
  print(txt)

  txt = f"i need {20 * 50} naira"
  print(txt)

  txt = "we are the so-called\"vikings\" from the north."

  txt = 'It\'s alright.'
print(txt) 

txt = "This will course damage \\ (becareful)."
print(txt) 

txt = "good\nday"
print(txt)

txt = "good\rWorld!"
print(txt) 

txt = "Hello\tWorld!"
print(txt) 


txt = "Hello \bWorld!"
print(txt) 

txt = "\110\145\154\154\157"
print(txt) 

txt = "\x48\x65\x6c\x6c\x6f"
print(txt) 

txt = "hello, and welcome to my world."
x = txt.capitalize()
print(x)

text = "PYTHON IS FUN"
print(text.casefold())

work = "Hello"
print(work.center(15, "-"))

text = "I love Python because Python is powerful"
count_python = text.count("Python")
print(count_python)

text = "Python is fun"
encoded_text = text.encode()
print(encoded_text)

text = "hello world"
print(text.endswith("world"))

data = "A\tB\tC\n10\t20\t30"
print(data.expandtabs(5))


text = "I love Python programming"
position = text.find("Python")
print(position)

text = "My name is {} and I love {}."
result = text.format("Okezuo", "Python")
print(result)

info = {"name": "Okezuo", "language": "Python"}
text = "My name is {name} and I love {language}."
print(text.format_map(info))

text = "I love Python programming"
position = text.index("Python")
print(position)


text = "Python3"
print(text.isalnum())

text = "Python"
print(text.isalpha())

text = "Hello123!"
print(text.isascii())

text = "12345"
print(text.isdecimal())

text = "12345"
print(text.isdigit())

text = "variable_name"
print(text.isidentifier())

text = "python"
print(text.islower())

text = "12345"
print(text.isnumeric())

text = "Hello World!"
print(text.isprintable())

text = "   "
print(text.isspace())

text = "Python Programming"
print(text.istitle())

text = "HELLO"
print(text.isupper())

words = ["Python", "is", "fun"]
sentence = " ".join(words)
print(sentence)

text = "Python"
print(text.ljust(10))

text = "Hello World!"
result = text.lower()
print(result)

text = "   Hello World!   "
result = text.lstrip()
print(result)

text = "hello"
table = str.maketrans("h", "j")
print(text.translate(table))



text = "Hello World!"
result = text.partition(" ")
print(result)

text = "I like apples"
result = text.replace("apples", "bananas")
print(result)

text = "Hello, welcome to my world."
result = text.rfind("o")
print(result)

text = "Hello, welcome to my world."
result = text.rindex("o")
print(result)

text = "cat"
result = text.rjust(10)
print(result)

text = "I love Python programming"
result = text.rpartition(" ")
print(result)

text = "apple,banana,cherry"
result = text.rsplit(",")
print(result)

text = "Hello\nWelcome\nPython"
result = text.splitlines()
print(result)

text = "Python programming"
result = text.startswith("Python")
print(result)

text = "   Hello World!   "
result = text.strip()
print(result)

text = "Hello World!"
result = text.swapcase()
print(result)

text = "welcome to python programming"
result = text.title()
print(result)

text = "hello"
table = str.maketrans("h", "j")
result = text.translate(table)
print(result)

text = "hello world"
result = text.upper()
print(result)

text = "42"
result = text.zfill(5)
print(result)








