import hashlib

iin = input("Введите ваш ИИН: ")

number = 0
while True:
    text = iin + str(number)  
    hash_value = hashlib.sha256(text.encode()).hexdigest()
    if hash_value.startswith("00"): 
        print("Нашли!")
        print("ИИН:", text)
        print("Хэш SHA256:", hash_value)
        break
    number += 1
