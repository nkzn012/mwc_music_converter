import Converter
import os

a = Converter.Converter()

def IsNumbering():
    return "On" if a.check_index() else "Off"

while True:
    menu = (
    "\n\n\n===============",
    "MWC MUSIC CONV",
    "==============="
    "\n\n",
    "1. Start",
    f"2. Numbering ({IsNumbering()})",
    "3. Change output path",
    f"4. Rename output files ({a.check_name()})",
    "\n0. Exit"
)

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
            if a._enable_index:
                a._enable_index = False
            elif not a._enable_index:
                a._enable_index = True
        case "3":
            print("\n\n\n..")
            i = input("Введите папку или путь (пример: output_music)\n-=> ")
            if not i:
                continue
            a._output = i
            input("Нажмите на enter чтобы продолжить...")
        case "0":
            quit()
        case "4":
            print("\n\n\n..")
            i = input("Введите новое название\n-=> ")
            if not i:
                continue
            a._name = i
            input("Нажмите на enter чтобы продолжить...")