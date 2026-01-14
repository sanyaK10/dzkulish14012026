purchase = int(input("Введіть суму покупки:"))
age = int(input("Введіть свій вік"))
if age < 18:
    discount = 10
elif age > 18 and age < 60:
    discount = 5
else:
    discount = 15
discount_amount = purchase * (discount / 100)
final_price = purchase - discount_amount
print(f'Підсумковa сумa з урахуванням знижки:{final_price}')

