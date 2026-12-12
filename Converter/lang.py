import Converter

class Lang:
    def __init__(self, default_lang:str="ru"):

        self.LANGS = ["ru","en"]

        if not default_lang or default_lang == "":
            raise ValueError("Вы забыли в кавычки вветси язык по дефолту. Уберите кавычки либо введите язык из доступных.")
            quit()
        error = 1
        for i in self.LANGS:
            if i == default_lang:
                self.default_lang = default_lang
                error = 0
        if error == 1:
            raise ValueError("Выбраный вам язык по дефолту нету из доступных.")
            quit()

        self.lang = self.default_lang

    def change(self,lang:str):
        error = 1
        for i in self.LANGS:
            if i == lang:
                self.lang = lang
                error = 0
                return
        if error == 1:
            raise("Выбраный вами язык недоступен.")
            quit()
    def get_text(self, text:str, conv:Converter.Converter=None):
        match text:
            case "menu":
                def IsNumbering():
                    return "On" if conv.check_index() else "Off"
                if self.lang == "ru":
                    menu_ru = (
                        "\n\n\n===============",
                        "MWC MUSIC CONV",
                        "==============="
                        "\n\n",
                        "1. Старт",
                        f"2. Нумерация ({IsNumbering()})",
                        "3. Сменить путь выходных файлов",
                        f"4. Сменить название выходных файлов ({conv.check_name()})",
                        f"\n5. Change language",
                        "\n0. Выйти"
                    )
                    return menu_ru
                elif self.lang == "en":
                    menu = (
                        "\n\n\n===============",
                        "MWC MUSIC CONV",
                        "==============="
                        "\n\n",
                        "1. Start",
                        f"2. Numbering ({IsNumbering()})",
                        "3. Change output path",
                        f"4. Rename output files ({conv.check_name()})",
                        f"\n5. Поменять язык",
                        "\n0. Exit"
                    )
                    return menu
            
            case "case1_error":
                if self.lang == "ru":
                    error_text = "Добавьте музыку в input_music!"
                    return error_text
                elif self.lang == "en":
                    error_text = "Add music to input_music!"
                    return error_text
            case "next":
                if self.lang == "ru":
                    return "Нажмите на enter чтобы продолжить..."
                elif self.lang == "en":
                    return "Press Enter to continue..."
            case "case3":
                if self.lang == "ru":
                    return "Введите папку или путь (пример: output_music)\n-=> "
                elif self.lang == "en":
                    return "Enter a folder or path (example: output_music)\n-=> "
            case "case4":
                if self.lang == "ru":
                    return "Введите новое название\n-=> "
                if self.lang == "en":
                    return "Enter a new name\n-=> "
            case _:
                return "Fatal error!!!"