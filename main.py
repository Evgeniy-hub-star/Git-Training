print('Hello John')
n = int(input('Введите число n'))
# Создаем первые 2 числа последовательности
fib = [0, 1] # Начальные элементы
for i in range(2, n):
    fib.append(fib[i-1] + fib[i-2])

#n=1

print(f"Список чисел Фибоначчи: {fib}")

## Задача 6 (работа  с функцией enumerate)

def even_indices(nums):
    return [i, for i, x in enumerate(nums) if x % 2 == 0]

list1 = [1, 2,5, 8, 10, 12]
print(even_indices(list1))
    
    