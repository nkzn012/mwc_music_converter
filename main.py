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
                print(language.get_text("case1_error"))
            input(language.get_text("next"))
        case "2":
            if a._enable_index:
                a._enable_index = False
            elif not a._enable_index:
                a._enable_index = True
        case "3":
            print("\n\n\n..")
            i = input(language.get_text("case3"))
            if not i:
                continue
            a._output = i
            input(language.get_text("next"))
        case "0":
            quit()
        case "4":
            print("\n\n\n..")
            i = input(language.get_text("case4"))
            if not i:
                continue
            a._name = i
            input(language.get_text("next"))
        case "5":
            if language.lang == "en":
                language.change("ru")
            elif language.lang == "ru":
                language.change("en")