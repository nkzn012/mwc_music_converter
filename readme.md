# MWC MUSIC CONVERTER
![GitHub License](https://img.shields.io/github/license/nkzn012/mwc_music_converter?v=1)
![Static Badge](https://img.shields.io/badge/Python-%3E%3D3.11-blue)
![GitHub Downloads (all assets, all releases)](https://img.shields.io/github/downloads/nkzn012/mwc_music_converter/total?v=1)
[![GitHub Release](https://img.shields.io/github/v/release/nkzn012/mwc_music_converter?include_prereleases)](https://github.com/nkzn012/mwc_music_converter/releases)

**Программа для конвертации своей музыки под игру My Winter Car/My summer Car.** Обычно нужно для добавления музыки в радио игры или в CD. Преимущество скрипта в том, что он конвертирует музыку многих типов в .ogg и сразу переименовывает как нужно. Достаточно будет после конвертации просто закинуть музыку в radio/cd1/cd2/cd3 и можно играть.
## Быстрый старт
Вам нужно будет поставить **Python** и **ffmpeg**. На винде будем все ставить через winget, а на линуксе каждый под свой системный пакетный менеджер.
### **Windows:**
```cmd
winget install -e --id Gyan.FFmpeg
```
```cmd
winget install -e --id Python.Python.3.14
```
### **Arch linux / Manjaro:**
```bash
sudo pacman -S ffmpeg
```
```bash
sudo pacman -S python
```
### **Ubuntu / Debian / Linux Mint:**
```bash
sudo apt update && sudo apt install ffmpeg
```
```bash
sudo apt update && sudo apt install python3
```
### **Fedora:**
```bash
sudo dnf install ffmpeg-free
```
```bash
sudo dnf install python3
```
### **Репозиторий:**
Вам нужно скачать последний **релиз** или **исходный код**. Быстро перейти к релизу можно нажав по шильдику с **release** и версией.

Далее можно просто скачать. Но если у вас есть **git**, то можно быстрее, прописав **команду** в консоль:
```git
git clone https://github.com/nkzn012/mwc_music_converter
```
## Как использовать
#### Если с релиза:
На линуксе чтобы его открыть достаточно запустить **sh скрпит** или прописать внутри репозитория:
```bash
python main.py
```
На виндовсе просто запустить **.bat файл** (start.bat)
#### Если исходный код:
Как 2 способ с линукса, прописать команду ```python main.py```.
#### Использование:
Все **очень** просто. Вам нужно положить все треки, которые нужно конвертировать в .ogg в папку **input_music**. Потом ввести цифру **1** чтобы запустить процесс конвертации. Время конвертации зависит от мощности компьютера и от кол-во треков, находящийся в **input_music**.

Все тесты проводились **на Windows 11* и **Arch Linux**.