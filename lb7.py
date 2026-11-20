a_list = [
    "Първи ред от текста.",
    "Втори ред от текста.",
    "Трети ред от текста."
]

try:
    content = "\n".join(a_list)
    print(content)

except TypeError:
    print("Грешка: Всички елементи в списъка трябва да са текст (стрингове).")
except ValueError as e:
    print(f"Грешка: {e}")
  

import math 
try:
  a = int(input("enter number: "))
  print("the square of", math.sqrt(a))
except ValueError:
  print("error ")
else:
  print("bye")