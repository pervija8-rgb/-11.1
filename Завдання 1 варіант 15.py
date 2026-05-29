import tkinter as tk
from tkinter import messagebox
import random

def generate_array():
    global arr
    # Беремо кількість елементів з поля вводу
    n = int(entry_n.get())
    # Генеруємо масив з випадковими числами (від -50 до 50, щоб були і додатні, і від'ємні)
    arr = [random.randint(-50, 50) for _ in range(n)]
    
    # Очищаємо перший список і виводимо туди наш масив
    listbox1.delete(0, tk.END)
    for num in arr:
        listbox1.insert(tk.END, num)

def sort_array():
    # Копіюємо масив, щоб не зіпсувати початковий
    sorted_arr = arr[:]
    n = len(sorted_arr)
    
    # Сортування методом екстремальних елементів (сортування вибором)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if sorted_arr[j] < sorted_arr[min_index]:
                min_index = j
        # Міняємо місцями поточний елемент з найменшим знайденим
        sorted_arr[i], sorted_arr[min_index] = sorted_arr[min_index], sorted_arr[i]

    # Виводимо відсортований масив у другий список
    listbox2.delete(0, tk.END)
    for num in sorted_arr:
        listbox2.insert(tk.END, num)

def calc_mean():
    # Відбираємо тільки додатні елементи
    positives = [x for x in arr if x > 0]
    
    # Рахуємо середнє арифметичне (сума поділена на кількість)
    mean_val = sum(positives) / len(positives)
    label_result.config(text=f"Середнє = {mean_val:.2f}")

# Функції для меню
def show_author():
    messagebox.showinfo("Про автора", "Студент")

def show_task():
    messagebox.showinfo("Умова задачі", "Підрахувати середнє арифметичне додатних елементів.\nСортування масиву методом екстремальних елементів.")

# Функції для контекстного меню (зміна кольору фону)
def set_light():
    root.config(bg="white")

def set_dark():
    root.config(bg="gray30")

def set_normal():
    root.config(bg="SystemButtonFace")

def show_context_menu(event):
    context_menu.tk_popup(event.x_root, event.y_root)

# Створення головного вікна
root = tk.Tk()
root.title("Масиви")
arr = []

# --- Створення Головного меню ---
menu_bar = tk.Menu(root)

# Підменю "Дії з масивом"
action_menu = tk.Menu(menu_bar, tearoff=0)
action_menu.add_command(label="Заповнити", command=generate_array)
action_menu.add_command(label="Сортувати", command=sort_array)
action_menu.add_command(label="Обчислити середнє", command=calc_mean)
menu_bar.add_cascade(label="Дії з масивом", menu=action_menu)

# Підменю "Про програму"
info_menu = tk.Menu(menu_bar, tearoff=0)
info_menu.add_command(label="Про автора", command=show_author)
info_menu.add_command(label="Умова задачі", command=show_task)
menu_bar.add_cascade(label="Про програму", menu=info_menu)

root.config(menu=menu_bar)

# --- Створення Контекстного меню ---
context_menu = tk.Menu(root, tearoff=0)
context_menu.add_command(label="Світлий", command=set_light)
context_menu.add_command(label="Темний", command=set_dark)
context_menu.add_command(label="Відновити початкові кольори", command=set_normal)

# Прив'язка правого кліку миші (Button-3) до вікна для виклику контекстного меню
root.bind("<Button-3>", show_context_menu)

# --- Розміщення віджетів (інтерфейс) ---
tk.Label(root, text="Вихідний масив").grid(row=0, column=0, padx=10, pady=5)
tk.Label(root, text="Посортований масив").grid(row=0, column=1, padx=10, pady=5)
tk.Label(root, text="Кількість елементів масиву:").grid(row=0, column=2, padx=10, pady=5)

listbox1 = tk.Listbox(root, height=15)
listbox1.grid(row=1, column=0, rowspan=4, padx=10, pady=5)

listbox2 = tk.Listbox(root, height=15)
listbox2.grid(row=1, column=1, rowspan=4, padx=10, pady=5)

entry_n = tk.Entry(root)
entry_n.grid(row=1, column=2, padx=10, pady=5, sticky="n")

tk.Button(root, text="Заповнити", command=generate_array).grid(row=2, column=2, sticky="ew", padx=10)
tk.Button(root, text="Сортувати", command=sort_array).grid(row=3, column=2, sticky="ew", padx=10)
tk.Button(root, text="Обчислити середнє", command=calc_mean).grid(row=4, column=2, sticky="ew", padx=10)

label_result = tk.Label(root, text="Середнє = ")
label_result.grid(row=5, column=2, pady=10)

root.mainloop()
