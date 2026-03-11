import random
import time
from datetime import date


# генерация случайного числа
def generate_number(a, b):
    return random.randint(a, b)


# загружение в лог-файл (history.txt)
def logger(date, secret_number, attempts, time_taken, score):
    with open(output_file_name, 'a', encoding='utf-8') as f:
        line = f"{date} | {secret_number} | {attempts} | {time_taken} | {score}\n"
        f.write(line)


# высчитывание количества очков
def score_engine(scores, time_answer, attempt):
    result_scores = scores - time_answer * 1 - attempt * 2
    return result_scores


# функция угадывания без подсказок
def guess_number(input_num, random_num):
    if input_num != random_num:
        print('Вы не угадали.')
    else:
        print('Вы угадали.')


# функция угадывания с подсказками
def guess_number_with_hints(input_num, random_num):
    if random_num > input_num:
        print('Загаданное число больше.')
    elif random_num < input_num:
        print('Загаданное число меньше.')
    else:
        print('Вы угадали.')


print('Это консольная игра под названием «Числовой квест».')

# вывод даты сегодня
today = date.today()  # текущая дата
print(f'Сегодня: {today}')

# определение переменных которые находтся в try (в try всегда не видны переменные)
begin_num = None  # начало диапозона угадывания чисел
end_num = None  # конец диапозона угадывания чисел
rand_num = None  # случайное сгенерированное число
num = None  # число введённое пользователем для угадывания
hints = None  # включение/отключние подсказок
time_answer = None  # время ответа пользователя
result = 0  # итоговые баллы
output_file_name = 'history.Txt'  # имя лог-файла
all_count_attempts = 0  # кол-во попыток за которое пользователь угадал число в игре
quick_solution_time = 10  # если пользователь отгадал меньше чем за это время то кол-во очков удваивается
selected_count_attempts = 0  # кол-во попыток за которое пользователь должен угадать число
scores = 0  # ввод начального баланса очков пользователя

# часть программы где вводим диапозон попытки и кол-во очков и режим без подсказок или с подсказками
while True:
    try:
        selected_count_attempts = int(input('Введите максимальное количество шансов на угадывание: '))
        scores = int(input('Введите начальное количество очков: '))
        begin_num = int(input('Введите число начало диапозона: '))
        end_num = int(input('Введите число конца диапозона: '))
        while True:  # цикл в котором я проверяю хочу ли я включить подсказки
            hints = input('Хотите включить подсказки? (да/нет) ').lower()
            if hints == 'да':
                print('Выбран режим с подсказками.')
                break
            elif hints == 'нет':
                print('Выбран режим без подсказок.')
                break
            else:
                print('Выберете только "да" или "нет": ')
                continue
        while end_num < begin_num:  # цикл где я проверя меньше ли начальный диапозон чем конечный диапозон
            print('Неверно. Конец диапозона должен быть больше начала диапозона!')
            end_num = int(input('Введите число конца диапозона: '))
        rand_num = generate_number(begin_num, end_num)
        break
    except ValueError:  # если я ввёл вместо числа в вводе какую-то хрень то начинаю сначала и предупреждаю
        print('Не верно. Начинаем сначала')

print('И так, начинаем угадывание!')

all_start_time = time.time()
# проверка на правильность ввода числа для угадывания
while selected_count_attempts > 0 <= result and num != rand_num:
    try:
        start = time.time()  # запускаем таймер
        num = int(input('Введите число для угадывания: '))
        time_answer = time.time() - start  # останавливаем таймер
        if begin_num > num or num > end_num:  # проверка находится ли ввод числа в заданном диапозоне
            while begin_num > num or num > end_num:
                num = int(input(
                    f'Указанное число вне диапозона, число должно быть между, {begin_num} и {end_num}. Введите число для угадывания: '))
            if hints == 'да':
                guess_number_with_hints(num, rand_num)  # вызов функции угадывания числа с подсказками
                if rand_num == num:
                    result = score_engine(scores, 0, 0)
                else:
                    result = score_engine(scores, time_answer, 1)
                all_count_attempts += 1
                selected_count_attempts = selected_count_attempts - 1  # уменьшение кол-ва попыток
            else:
                guess_number(num, rand_num)  # вызов функции без подсказок
                if rand_num == num:
                    result = score_engine(scores, 0, 0)
                else:
                    result = score_engine(scores, time_answer, 1)
                all_count_attempts += 1
                selected_count_attempts = selected_count_attempts - 1  # уменьшение кол-ва попыток
        else:
            if hints == 'да':
                guess_number_with_hints(num, rand_num)  # вызов функции угадывания числа с подсказками
                if rand_num == num:
                    result = score_engine(scores, 0, 0)
                else:
                    result = score_engine(scores, time_answer, 1)
                all_count_attempts += 1
                selected_count_attempts = selected_count_attempts - 1  # уменьшение кол-ва попыток
            else:
                guess_number(num, rand_num)  # вызов функции без подсказок
                if rand_num == num:
                    result = score_engine(scores, 0, 0)
                else:
                    result = score_engine(scores, time_answer, 1)
                all_count_attempts += 1
                selected_count_attempts = selected_count_attempts - 1  # уменьшение кол-ва попыток
    except ValueError:
        print('Не верный символ, нужно число. Попробуйте еще раз!')
if selected_count_attempts == 0:
    print('У вас закончились попытки. Игра закончена.')
elif rand_num == num:
    print('Вы угадали за', all_count_attempts, 'попыток/попытки.')
    all_end_time = time.time() - all_start_time
    print('Вы угадали число за', all_end_time, 'секунд.')
    if all_end_time < quick_solution_time:
        print('БОНУС! Вы угадали число меньше чем за 10 сек. Ваш итоговый баланс очков удваивается.')
        result = result * 2
    print('Ваши итоговые баллы:', result)
    print()
    print(f'Результаты игры были добавлены в {output_file_name}')
elif result <= 0:
    print('Игра закончена. Ваш баланс очков стал равен 0 или меньше нуля.')
    all_end_time = time.time() - all_start_time
    logger(today, rand_num, all_count_attempts, all_end_time, result)
    print()
    print(f'Результаты игры были добавлены в {output_file_name}')
