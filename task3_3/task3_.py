import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d
from scipy.optimize import minimize_scalar, root_scalar
from scipy.integrate import quad

# Чтобы русские буквы на графике отображались нормальноpip install -r task3_3\requirements.txt
plt.rcParams['font.sans-serif'] = ['Arial']
plt.rcParams['axes.unicode_minus'] = False

# Исходные данные: часы (0-23) и температура в теплице.
# Некоторые значения пропущены (nan) из-за сбоя системы.
hours = np.arange(24)
temp = np.array([
    18.0, 19.0, np.nan, 20.5, 21.0, np.nan, 23.0, 25.0,
    26.5, np.nan, 28.0, 29.0, 28.5, 27.0, np.nan, 25.5,
    24.5, 23.5, np.nan, 22.5, 21.5, 21.0, np.nan, 19.0
])

# Оставляем только известные точки (без пропусков)
mask = ~np.isnan(temp)
known_hours = hours[mask]
known_temp = temp[mask]

# 1. Восстановление температуры на каждый час (scipy.interpolate)
# Используем кубическую интерполяцию для плавной кривой
func = interp1d(known_hours, known_temp, kind='cubic', fill_value='extrapolate')
temp_full = func(hours)

print("Восстановленная температура по часам:")
for h in range(24):
    print("  Час", h, ":", round(temp_full[h], 2), "°C")

# 2. Поиск максимума и минимума (scipy.optimize)
res_max = minimize_scalar(lambda x: -func(x), bounds=(0, 23), method='bounded')
res_min = minimize_scalar(lambda x: func(x), bounds=(0, 23), method='bounded')

max_temp = -res_max.fun
max_time = res_max.x
min_temp = res_min.fun
min_time = res_min.x

print("\nСамая высокая температура:", round(max_temp, 2), "°C в", round(max_time, 2), "ч")
print("Самая низкая температура:", round(min_temp, 2), "°C в", round(min_time, 2), "ч")

# 3. Средняя температура за день (scipy.integrate)
area, _ = quad(func, 0, 23)
avg_temp = area / 23
print("Средняя температура за день:", round(avg_temp, 2), "°C")

# 4. Точное время пересечения отметки 22°C (scipy.optimize.root_scalar)
# На графике видно, что утром температура переходит с ниже 22 на выше 22
def diff(x):
    return func(x) - 22.0

root = root_scalar(diff, bracket=[2, 6])
cross_time = root.root
print("Температура пересекла 22°C в", round(cross_time, 2), "ч")

# 5. Построение графика
plt.figure(figsize=(10, 5))
plt.plot(hours, temp, 'ro', label='Исходные данные (с пропусками)')
plt.plot(hours, temp_full, 'b-', label='Восстановленная кривая')
plt.axhline(22, color='g', linestyle='--', label='Норма 22°C')
plt.plot(max_time, max_temp, 'g^', markersize=10, label='Максимум')
plt.plot(min_time, min_temp, 'rv', markersize=10, label='Минимум')
plt.xlabel('Час суток')
plt.ylabel('Температура, °C')
plt.title('Температура в теплице за сутки')
plt.legend()
plt.grid(True)
plt.savefig('task3_3/task3_plot.png')
plt.show()