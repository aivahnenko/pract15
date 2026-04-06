crop = input('Введите ваше растение в формате: Растение1 цвет1 размер1 рост1, и тд ')
plants = crop.split(', ')
print('Растения на ферме:')
for plant in plants:
    print(plant)

cross = input('Введите список возможных гибридов в формате: Название1+Название2=НазваниеГибрида1; и тд ')
parents = input('Введите два названия растений для скрещивания (через пробел) ').split()

pair1 = parents[0] + '+' + parents[1]
pair2 = parents[1] + '+' + parents[0]

if pair1 in cross:
    for item in cross.split('; '):
        if pair1 + '=' in item:
            print('Получен гибрид:', item.split('=')[1])
            hybrid_name = item.split('=')[1]
elif pair2 in cross:
    for item in cross.split('; '):
        if pair2 + '=' in item:
            print('Получен гибрид:', item.split('=')[1])
            hybrid_name = item.split('=')[1]
else:
    print('Эти растения нельзя скрестить')
    hybrid_name = None
if hybrid_name:
    # Определение цвета
    if parents[0] <= parents[1]:
        winner = parents[0]
    else:
        winner = parents[1]
    for plant in plants:
        if plant[:len(winner)] == winner:
            color = plant.split()[1]
            break
    print('Цвет гибрида:', color)
    # Определение размера
    for plant in plants:
        if plant[:len(parents[0])] == parents[0]:
            size1 = plant.split()[2]
            break

    for plant in plants:
        if plant[:len(parents[1])] == parents[1]:
            size2 = plant.split()[2]
            break

    sizes = ['малый', 'средний', 'крупный']
    if size1 == size2:
        hybrid_size = size1
    else:
        # Находим меньший и больший
        if sizes.index(size1) < sizes.index(size2):
            smaller = size1
            larger = size2
        else:
            smaller = size2
            larger = size1
        hybrid_size = smaller + '/' + larger
    print('Размер гибрида:', hybrid_size)
    # Определение скорости роста
    for plant in plants:
        if plant[:len(parents[0])] == parents[0]:
            speed1 = plant.split()[3]
            break

    for plant in plants:
        if plant[:len(parents[1])] == parents[1]:
            speed2 = plant.split()[3]
            break

    speeds = ['медленный', 'средний', 'быстрый']
    if speeds.index(speed1) <= speeds.index(speed2):
        hybrid_speed = speed1
    else:
        hybrid_speed = speed2
    print('Скорость роста гибрида:', hybrid_speed)