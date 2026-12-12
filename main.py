import Converter
import os

from Converter import lang

a = Converter.Converter()
language = lang.Lang()

while True:
    text = language.get_text("menu", a)
    for item in text:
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
        case "5":
            if language.lang == "en":
                language.change("ru")
            elif language.lang == "ru":
                language.change("en")