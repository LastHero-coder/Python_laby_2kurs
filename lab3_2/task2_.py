import numpy as np

# Фиксируем seed, чтобы оценки были одинаковыми при каждом запуске
np.random.seed(42)

# 22 студента, 5 предметов, оценки от 4 до 10
students_count = 22
subjects_count = 5
grades = np.random.randint(4, 11, size=(students_count, subjects_count))

print("Таблица оценок (22 студента x 5 предметов):")
print(grades)

# 1. Средний балл каждого студента
student_avg = grades.mean(axis=1)
print("\nСредний балл каждого студента:")
for i in range(students_count):
    print("  Студент", i + 1, ":", round(student_avg[i], 2))

# 2. Лучший и худший студент
best_idx = np.argmax(student_avg)
worst_idx = np.argmin(student_avg)
print("\nЛучший студент: №" + str(best_idx + 1), "| средний балл:", round(student_avg[best_idx], 2))
print("Худший студент: №" + str(worst_idx + 1), "| средний балл:", round(student_avg[worst_idx], 2))

# 3. Средний балл по каждому предмету
subject_avg = grades.mean(axis=0)
print("\nСредний балл по предметам:")
for i in range(subjects_count):
    print("  Предмет", i + 1, ":", round(subject_avg[i], 2))

# 4. Самый простой и самый сложный предмет
easiest_idx = np.argmax(subject_avg)
hardest_idx = np.argmin(subject_avg)
print("\nСамый простой предмет: №" + str(easiest_idx + 1), "| средний балл:", round(subject_avg[easiest_idx], 2))
print("Самый сложный предмет: №" + str(hardest_idx + 1), "| средний балл:", round(subject_avg[hardest_idx], 2))

# 5. Распределение стипендиального фонда (20000 руб.)
fund = 20000
scholarships = fund * student_avg / student_avg.sum()

print("\nРаспределение стипендиального фонда (" + str(fund) + " руб.):")
for i in range(students_count):
    print("  Студент", i + 1, ":", round(scholarships[i], 2), "руб.")