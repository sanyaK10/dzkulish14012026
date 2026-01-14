first_lesson = int(input("Введіть оцінку з першого предмету(1-5)"))
second_lesson = int(input("Введіть оцінку з другого предмету(1-5)"))
third_lesson = int(input("Введіть оцінку з третього предмету(1-5)"))
fourth_lesson = int(input("Введіть оцінку з четвертого предмету(1-5)"))
if first_lesson < 3 or second_lesson < 3 or third_lesson < 3 or fourth_lesson < 3:
    print("Не допущено")
elif first_lesson >= 4 and second_lesson >= 4 and third_lesson >= 4 and fourth_lesson >= 4:
    print("Допущено з відзнакою")
else :
    print("Допущено")
