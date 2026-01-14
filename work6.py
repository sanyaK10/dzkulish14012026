age = int(input("Введіть вік машини"))
mileage = int(input("Введіть пробіг машини"))
if age < 3 and mileage < 30000:
    print("Автомобіль у відмінному стані")
elif  age < 10 and age > 3 and mileage < 100000 and mileage > 30000:
    print("Автомобіль у хорошому стані")
else :
    print("Автомобіль потребує перевірки")