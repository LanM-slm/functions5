#Написать функцию, которая принимает число и проверяет, является ли оно палиндромом.
def palindrom_number(number):
    if str(number) == str(number)[::-1]:
        return True
    return False

number = 909
number1 = 89
print(palindrom_number(number))
print(palindrom_number(number1))

#Написать функцию, которая принимает число и возвращает ближайшее к нему число-палиндром.
def nearest_palindrom_number(number):
    ml = []
    for el in range(10, number + 100):
        if str(el) == str(el)[::-1]:
            ml.append(el)
    return ml[-1]

number = 890
print(nearest_palindrom_number(number))

#Написать функцию, которая принимает список и возвращает количество строк в списке.
def string_count(listt):
    count = 0
    for el in listt:
        if type(el) == str:
            count += 1
    return count

ml = ['hello', 90, True, 9.8, 'world', False]
print(string_count(ml))

#Написать функцию, которая принимает список и возвращает максимальное число в списке.
def maximal_number(listt):
    ml = []
    for el in listt:
        if type(el) == int:
            ml.append(el)
    return max(ml)

mn = ['hello', 89, 78, 6, 123, 78, 'world', True, 78]
print(maximal_number(mn))

#Написать функцию, которая принимает список и возвращает все двузначные чётные числа из списка.
def even_numbers(ml):
    mn = []
    for el in ml:
        if len(str(el)) == 2:
            if el % 2 == 0:
                mn.append(el)
    return mn

numbers = [890, 78, 67, 46, 234, 56, 908]
print(even_numbers(numbers))

#Написать функцию, которая принимает список и возвращает среднее арифметическое чисел в списке.
def average_of_numbers(ml):
    mn = []
    for el in ml:
        if type(el) == int:
            mn.append(el)
            avg = sum(mn) / len(mn)
    return avg

numbers = ['hello', 89, 'world', 7, 46, 5]
print(average_of_numbers(numbers))

#Написать функцию, которая принимает список строк и возвращает список, содержащий длины этих строк.
def length_of_strings(ml):
    ms = []
    for el in ml:
        ms.append(len(el))
    return ms

strings = ['hello', 'world', 'memory', 'apple']
print(length_of_strings(strings))

#Написать функцию, которая принимает список и возвращает числа, отсортированные по убыванию.
def sorted_numbers(ml):
    ml1 = sorted(ml)
    return ml1[::-1]

numbers = [890, 78, 67, 46, 234, 56, 908]
print(sorted_numbers(numbers))

#Написать функцию, которая принимает список и возвращает строки, отсортированные по убыванию их длины
def sorted_strings(ml):
    length = length_of_strings(ml)
    length1 = sorted(length)
    return length1[::-1]

strings = ['hello', 'world', 'memory', 'apple']
print(sorted_strings(strings))

#Написать функцию, которая принимает список строк и возвращает строку с наибольшим количеством гласных.
def count_of_vowels(strings):
    ml = {}
    for el in strings:
        count = 0
        for j in el:
           if j in 'aiouey':
               count += 1
               ml[el] = count
    maximal = 0
    max_vowels = ''
    for k, v in ml.items():
        if v > maximal:
            maximal = v
            max_vowels = k
    return max_vowels

strings = ['ello', 'beautiful', 'world']
print(count_of_vowels(strings))
        
            
            
               
            








