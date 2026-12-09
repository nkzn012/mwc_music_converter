import Converter
import os

a = Converter.Converter()

menu = (
    "\n\n\n===============",
    "MWC MUSIC CONV",
    "==============="
    "\n\n",
    "1. Start",
    "2. Change output path\n",
    "3. Exit"
)

while True:
    for item in menu:
        print(item)
    choice = input("\n-=> ")

    match choice:
        case "1":
            print("\n\n\n..")
            b = a.start()
            if b == 1:
                print("Добавьте музыку в input_music!")
            input("Нажмите на enter чтобы продолжить...")
        case "2":
            print("\n\n\n..")
            i = input("Введите папку или путь (пример: output_music)\n-=> ")
            if not i:
                continue
            a._output = i
            input("Нажмите на enter чтобы продолжить...")
        case "3":
            quit()