crop = input('Введите ваше растение в формате: Растение1 цвет1 размер1 рост1, и тд ')
plants = crop.split(', ')
print('Растения на ферме:')
for plant in plants:
    print(plant)
