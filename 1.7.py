line = input('Введите строку из 25 символов 0, 1, л, м, ф, з, н ')
emoji = {
    '0': '⬜', '1': '⬛', 'л': '🔷',
    'м': '🪙', 'ф': '🟫', 'з': '🐷', 'н': '⭐'
}
new_line = ''.join(emoji.get(ch, ch) for ch in line)
line_list = list(new_line)
if len(line_list) == 25:
    line1 = line_list[:5]
    line2 = line_list[5:10]
    line3 = line_list[10:15]
    line4 = line_list[15:20]
    line5 = line_list[20:25]
    print(*line1)
    print(*line2)
    print(*line3)
    print(*line4)
    print(*line5)
else:
    print(f"Ошибка: введено {len(line_list)} символов, а нужно 25")
for i in range(5):
     for j in range(5):
            if line_list[i*5 + j] == '⭐':
                ni, nj = i, j
                print(f'Начальная точка найдена: строка {i}, столбец {j}')
for i in range(5):
     for j in range(5):
            if line_list[i*5 + j] == '🟫':
                fi, fj = i, j
                print(f'Конечная точка найдена: строка {i}, столбец {j}')
dist= abs(ni - fi) + abs(nj - fj)
print(f'расстояние между входом и выходом в шагах {dist}')
money = 0
for i in range(5):
     for j in range(5):
            if line_list[i*5 + j] == '🪙':
                money += 1
print(f'Монет собрано: 🪙 х{money}')
traps = 0
for i in range(5):
     for j in range(5):
            if line_list[i*5 + j] == '🔷':
                traps += 1
enem = 0
for i in range(5):
     for j in range(5):
            if line_list[i*5 + j] == '🐷':
                enem += 5
total = traps + enem
rem = 10 - total
print('HP игрока: ', '♥ ' * rem + '♡ ' * total)
