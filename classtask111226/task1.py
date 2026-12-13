# Задача 1 (3 б.). Поле, яке слухається кнопки. Створи проєкт з полем і кнопкою.
# • Поле: ширина 20 символів; товщина рамки 5 пікселів; відступ від верхньої межі вікна 40
# пікселів.
# • Кнопка: ширина 12 символів; відступ від поля 15 пікселів; текст на кнопці: твоє ім’я; колір
# тексту білий (white); колір фону зелений (green).
# Створи обробник події Click для кнопки, який для поля: встановить жовтий колір фону (yellow),
# шрифт Times New Roman розміром 16, збільшить ширину на 10 символів, встановить синій колір
# тексту (blue) і виведе в поле текст «Поле слухається кнопки!».

import tkinter as tk

MY_NAME = "Нікіта"

window = tk.Tk()
window.title("task1")
window.geometry("1000x200")


def button_on_click(event):
    my_entry.configure(bg="yellow")
    my_entry.configure(fg="blue")
    my_entry.configure(font=("Times New Roman", 16))
    my_entry.configure(width=20 + 10)
    my_entry.delete(0, tk.END)
    my_entry.insert(0, "Поле слухається кнопки!")


if __name__ == "__main__":
    my_entry = tk.Entry(width=20, bd=5)
    my_entry.pack(pady=40)
    button = tk.Button(
        text=MY_NAME,
        width=12,
        fg="white",
        bg="green",
    )
    button.pack(pady=15)
    button.bind("<ButtonRelease-1>", button_on_click)
    window.mainloop()