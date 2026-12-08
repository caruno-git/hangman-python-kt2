from pathlib import Path
from random import choice

ROOT = Path(__file__).resolve().parent
ALPHABET = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
LAST_STAGE = 6


def choose_word():
    lines = (ROOT / 'words.txt').read_text(encoding='utf-8').splitlines()
    return choice([line.split('|', 1) for line in lines if line.strip()])


def draw(stage):
    file = ROOT / f'stage{stage}.txt'
    print(file.read_text(encoding='utf-8'))


def mask(word, guesses):
    return ' '.join(letter if letter in guesses else '_' for letter in word)


def play():
    word, hint = choose_word()
    guesses = set()
    mistakes = 0
    print('Подсказка:', hint)
    draw(mistakes)
    while mistakes < LAST_STAGE:
        print(mask(word, guesses))
        guess = input('Введите букву или слово целиком: ').strip().lower()
        if not guess or any(letter not in ALPHABET for letter in guess):
            print('Используйте буквы русского алфавита.')
            continue
        if guess in guesses:
            print('Такой ответ уже был.')
            continue
        guesses.add(guess)
        if guess == word or all(letter in guesses for letter in word):
            print('Победа! Слово:', word)
            return
        if len(guess) != 1 or guess not in word:
            mistakes += 1
            draw(mistakes)
    print('Попытки закончились. Слово:', word)
