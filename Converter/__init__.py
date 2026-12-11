import os
import subprocess

__all__ = ["Converter"]

class Converter:

    def __init__(
        self,
        input_:str = "input_music",
        output_:str = "output_music",
        name:str = "track",
        enable_index:bool = True
        ):
            self._input = input_
            self._output = output_
            self._name = name
            self._enable_index:bool = enable_index

            self._SUPPORTED_FORMATS = (".mp3", ".wav", ".flac", ".m4a", ".aac")

    def start(self):
        os.makedirs(self._input, exist_ok=True)
        os.makedirs(self._output, exist_ok=True)

        files = [
            f for f in sorted(os.listdir(self._input))
            if f.lower().endswith(self._SUPPORTED_FORMATS)
        ]

        if not files:
            return 1
        else:
            for index, filename in enumerate(files, start=1):

                input_path = os.path.join(self._input, filename)
                if self._enable_index:
                    output_filename = f"{self._name}{index}.ogg"
                else:
                    output_filename = f"{self._name}.ogg"
                output_path = os.path.join(self._output, output_filename)

                command = [
                    "ffmpeg",
                    "-y",
                    "-i", input_path,
                    "-c:a", "libvorbis",
                    "-ar", "44100",
                    "-ac", "2",
                    "-q:a", "7",
                    output_path
                ]

                print(f"[CNV]Конвертация: {filename} --> {output_filename}")
                subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"[CNV]Готово. Сконвертировано было {len(files)} треков.")
            return 0
    
    def check_index(self):
        return self._enable_index
    def check_name(self):
        return self._name


