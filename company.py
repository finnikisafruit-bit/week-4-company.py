"""
В этот раз у нас есть компания, в ней отделы, в отделах люди. У людей есть имя, должность и зарплата.
Ваши задачи такие:
1. Вывести названия всех отделов
2. Вывести имена всех сотрудников компании.
3. Вывести имена всех сотрудников компании с указанием отдела, в котором они работают.
4. Вывести имена всех сотрудников компании, которые получают больше 100к.
5. Вывести позиции, на которых люди получают меньше 80к (можно с повторениями).
6. Посчитать, сколько денег в месяц уходит на каждый отдел – и вывести вместе с названием отдела
Второй уровень:
7. Вывести названия отделов с указанием минимальной зарплаты в нём.
8. Вывести названия отделов с указанием минимальной, средней и максимальной зарплаты в нём.
9. Вывести среднюю зарплату по всей компании.
10. Вывести названия должностей, которые получают больше 90к без повторений.
11. Посчитать среднюю зарплату по каждому отделу среди девушек (их зовут Мишель, Николь, Кристина и Кейтлин).
12. Вывести без повторений имена людей, чьи фамилии заканчиваются на гласную букву.
Третий уровень:
Теперь вам пригодится ещё список taxes, в котором хранится информация о налогах на сотрудников из разных департаметов.
Если department None, значит, этот налог применяется ко всем сотрудникам компании.
Иначе он применяется только к сотрудникам департмента, название которого совпадает с тем, что записано по ключу department.
К одному сотруднику может применяться несколько налогов.
13. Вывести список отделов со средним налогом на сотрудников этого отдела.
14. Вывести список всех сотредников с указанием зарплаты "на руки" и зарплаты с учётом налогов.
15. Вывести список отделов, отсортированный по месячной налоговой нагрузки.
16. Вывести всех сотрудников, за которых компания платит больше 100к налогов в год.
17. Вывести имя и фамилию сотрудника, за которого компания платит меньше всего налогов.
"""

departments = [
    {
        "title": "HR department",
        "employers": [
            {"first_name": "Daniel", "last_name": "Berger", "position": "Junior HR", "salary_rub": 50000},
            {"first_name": "Michelle", "last_name": "Frey", "position": "Middle HR", "salary_rub": 75000},
            {"first_name": "Kevin", "last_name": "Jimenez", "position": "Middle HR", "salary_rub": 70000},
            {"first_name": "Nicole", "last_name": "Riley", "position": "HRD", "salary_rub": 120000},
        ]
    },
    {
        "title": "IT department",
        "employers": [
            {"first_name": "Christina", "last_name": "Walker", "position": "Python dev", "salary_rub": 80000},
            {"first_name": "Michelle", "last_name": "Gilbert", "position": "JS dev", "salary_rub": 85000},
            {"first_name": "Caitlin", "last_name": "Bradley", "position": "Teamlead", "salary_rub": 950000},
            {"first_name": "Brian", "last_name": "Hartman", "position": "CTO", "salary_rub": 130000},
        ]
    },
]

taxes = [
    {"department": None, "name": "vat", "value_percents": 13},
    {"department": "IT Department", "name": "hiring", "value_percents": 6},
    {"department": "BizDev Department", "name": "sales", "value_percents": 20},
]
# Первый уровень:
# 1. Вывести названия всех отделов
print('Задание 1')
name_department = [department["title"] for department in departments]

print('Название отделов:')
print(*name_department, sep = '\n')
print()

# 2. Вывести имена всех сотрудников компании.
print('Задание 2')
names_of_employes = [f'{employer["first_name"]} {employer["last_name"]}' for department in departments for employer in department["employers"]]
print('Имена сотрудников:')
print(*names_of_employes, sep = '\n')
print()

# 3. Вывести имена всех сотрудников компании с указанием отдела, в котором они работают.
print('Задание 3')
names_of_employes_from_department = [f'{employer["first_name"]} {employer["last_name"]} - {department["title"]}' for department in departments for employer in department["employers"]]

print('Имена сотрудников - Название отдела')
print(*names_of_employes_from_department, sep = '\n')
print()

# 4. Вывести имена всех сотрудников компании, которые получают больше 100к.
print('Задание 4')
names_of_employes_with_high_salary = [f'{employer["first_name"]} {employer["last_name"]}' for department in departments for employer in department["employers"] if employer["salary_rub"] > 100_000]

print('Имена и фамилии сотрудников компании, которые получают больше 100к:')
print(*names_of_employes_with_high_salary, sep = '\n')
print()

# 5. Вывести позиции, на которых люди получают меньше 80к (можно с повторениями).
print('Задание 5')
position_of_employes_with_low_salary = [f'{employer["position"]}' for department in departments for employer in department["employers"] if employer["salary_rub"] < 80_000]

print('Должности сотрудников компании, которые получают меньше 80к:')
print(*position_of_employes_with_low_salary, sep = '\n')
print()

# 6. Посчитать, сколько денег в месяц уходит на каждый отдел – и вывести вместе с названием отдела
print('Задание 6')
total_salary_of_department_list = [ f"{department['title']} - {sum(employer['salary_rub'] for employer in department['employers'])} рублей" for department in departments ]

print('Зарплаты на каждый отдел:')
print(*total_salary_of_department_list, sep='\n')
print()

# Второй уровень:
# 7. Вывести названия отделов с указанием минимальной зарплаты в нём.
print('Задание 7')
total_salary_of_department_list = [ f"{department['title']} - {min(employer['salary_rub'] for employer in department['employers'])} рублей" for department in departments ]

print('Зарплаты на каждый отдел:')
print(*total_salary_of_department_list, sep='\n')
print()

# 8. Вывести названия отделов с указанием минимальной, средней и максимальной зарплаты в нём.
print('Задание 8')
total_salary_of_department_list = [ f"{department['title']} - Минимальная зарплата {min(employer['salary_rub'] for employer in department['employers'])} рублей; Средняя зарплата {sum(employer['salary_rub'] for employer in department['employers']) / len(department['employers'])} рублей; Максимальная зарплата {max(employer['salary_rub'] for employer in department['employers'])} рублей" for department in departments ]

print('Зарплаты на каждый отдел:')
print(*total_salary_of_department_list, sep='\n')
print()

# 9. Вывести среднюю зарплату по всей компании.
print('Задание 9')
total = sum(employee["salary_rub"] for department in departments for employee in department["employers"])
number_of_employee = sum(len(department["employers"]) for department in departments)
average_salary_company = total/number_of_employee

print(f'Средняя зарплата по компании {average_salary_company} рублей')
print()

# 10. Вывести названия должностей, которые получают больше 90к без повторений.
print('Задание 10')
name_position_salary_more_90 = []
for department in departments:
   for employee in department["employers"]:
       if employee["salary_rub"] > 90000:
               name_position_salary_more_90.append(employee["position"])
name_position_salary_more_90 = set(name_position_salary_more_90)

print('Название должностей, которые получают больше 90к:')    
print(*name_position_salary_more_90, sep = '\n')
print()

# 11. Посчитать среднюю зарплату по каждому отделу среди девушек (их зовут Мишель, Николь, Кристина и Кейтлин).
print('Задание 11')
girls_name = ['Michelle', 'Nicole', 'Christina', 'Caitlin']
average_girls_salary_of_department = {}
for department in departments:
   count_of_girl = 0  
   total_girl_salary_of_department = 0
   for employee in department["employers"]:
       if employee["first_name"] in ['Michelle', 'Nicole', 'Christina', 'Caitlin']:
           count_of_girl += 1
           total_girl_salary_of_department += employee["salary_rub"]
   average_girls_salary_of_department[department["title"]] = total_girl_salary_of_department / count_of_girl
  
print('Средняя зарплата девушек по отделу:')
for department, salary in average_girls_salary_of_department.items():
   print(f"{department} - {salary} рублей")
print()


# 12. Вывести без повторений имена людей, чьи фамилии заканчиваются на гласную букву.
print('Задание 12')
vowels = {'a', 'e', 'i', 'o', 'u', 'y'}
names_last_char_surname_is_vowel = []
for department in departments:
   for employee in department["employers"]:
       if employee["last_name"][-1] in vowels:
           names_last_char_surname_is_vowel.append(employee["first_name"])
names_last_char_surname_is_vowel = set(names_last_char_surname_is_vowel)

print('Имена, чьи фамилии заканчиваются на гласную:')
print(*names_last_char_surname_is_vowel, sep = '\n')
print()

# Третий уровень:
# 13. Вывести список отделов со средним налогом на сотрудников этого отдела.
print('Задание 13')
average_tax_of_department = {}
for department in departments:
   total_tax_of_department = 0  
   count_of_tax = 0  
   for tax in taxes:
       if tax["department"] is None:
           total_tax_of_department += tax["value_percents"]
           count_of_tax += 1
       elif tax["department"].lower() == department["title"].lower():
           total_tax_of_department += tax["value_percents"]
           count_of_tax += 1
   average_tax_of_department[department["title"]] = total_tax_of_department/count_of_tax

print('Cредний налог сотрудников отделa:')
for department, petcent_tax in average_tax_of_department.items():
   print(f'{department} - {petcent_tax}%')
print()

# 14. Вывести список всех сотредников с указанием зарплаты "на руки" и зарплаты с учётом налогов.
print('Задание 14')
for department in departments:
   for employee in department["employers"]:
       salary_before_tax = employee["salary_rub"]
       total_tax = 0
       for tax in taxes:
           if tax["department"] is None:
               total_tax += tax["value_percents"]
           elif  tax["department"].lower() == department["title"].lower():
               total_tax += tax["value_percents"]
       salary_after_tax = salary_before_tax - salary_before_tax * total_tax / 100

       print(f'{employee["first_name"]} {employee["last_name"]}: зарплата до налогов - {salary_before_tax} рублей, зарплата после налогов - {salary_after_tax} рублей')
print()

# 15. Вывести список отделов, отсортированный по месячной налоговой нагрузки.
print('Задание 15')
month_tax_load = []
for department in departments:
   total_month_tax_load_of_department = 0
   for employee in department["employers"]:
       salary_before_tax = employee["salary_rub"]
       total_tax = 0
       for tax in taxes:
           if tax["department"] is None:
               total_tax += tax["value_percents"]
           elif  tax["department"].lower() == department["title"].lower():
               total_tax += tax["value_percents"]
       total_month_tax_load_of_department += salary_before_tax * total_tax / 100 
   month_tax_load.append((department["title"], total_month_tax_load_of_department))
sorted_month_tax_load = sorted(month_tax_load, key=lambda x: x[1], reverse=True)

print('Месячная налоговая нагрузка по отделам:')
for department, month_tax_load in sorted_month_tax_load:
   print(f'{department} - {month_tax_load} рублей')
print()

# 16. Вывести всех сотрудников, за которых компания платит больше 100к налогов в год.
print('Задание 16')
names_total_year_tax_more_100K = []
month = 12
for department in departments:
  for employee in department["employers"]:
      salary_before_tax = employee["salary_rub"]
      total_tax = 0
      for tax in taxes:
          if tax["department"] is None:
              total_tax += tax["value_percents"]
          elif  tax["department"].lower() == department["title"].lower():
              total_tax += tax["value_percents"]          
      total_year_tax = month * salary_before_tax * total_tax / 100
      if total_year_tax > 100_000:
          names_total_year_tax_more_100K.append(f'{employee["first_name"]} {employee["last_name"]}')

print('Список сотрудников, за которых компания платит больше 100к налогов в год:')          
print(*names_total_year_tax_more_100K, sep = '\n')
print()

# 17. Вывести имя и фамилию сотрудника, за которого компания платит меньше всего налогов.
print('Задание 17')
names_tax = {}
for department in departments:
  for employee in department["employers"]:
      salary_before_tax = employee["salary_rub"]
      total_tax = 0
      for tax in taxes:
          if tax["department"] is None:
              total_tax += tax["value_percents"]
          elif  tax["department"].lower() == department["title"].lower():
              total_tax += tax["value_percents"]            
      total_month_tax =  salary_before_tax * total_tax / 100
      names_tax[f'{employee["first_name"]} {employee["last_name"]}'] = total_month_tax
name_min_tax = min(names_tax, key=names_tax.get)

print('Компания платит меньше всего налогов за:')
print(f'{name_min_tax} - {names_tax[name_min_tax]} рублей в месяц') 