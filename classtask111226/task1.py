# Задача 1 (3 б.). Поле, яке слухається кнопки. Створи проєкт з полем і кнопкою.
# • Поле: ширина 20 символів; товщина рамки 5 пікселів; відступ від верхньої межі вікна 40
# пікселів.
# • Кнопка: ширина 12 символів; відступ від поля 15 пікселів; текст на кнопці: твоє ім’я; колір
# тексту білий (white); колір фону зелений (green).
# Створи обробник події Click для кнопки, який для поля: встановить жовтий колір фону (yellow),
# шрифт Times New Roman розміром 16, збільшить ширину на 10 символів, встановить синій колір
# тексту (blue) і виведе в поле текст «Поле слухається кнопки!».

import tkinter as tk

clic_count = 0
FONT = ('Times New Roma', 15)
window = tk.Tk()
window.title("task071226")
window_size = '1000x200'

class uEntery():
    def __init__(self):
        self.entery = tk.Entry()
    
    @property
    def uInput(self):
        return float(self.entery.get())
    
    def pack(self, x=10, y=10):
        self.entery.pack(padx=x, pady=y)

    def add_end(text):
        return
    
    def clean():
        self.entery

def button_on_clic(event):
    global clic_count
    button.configure(
        text="Kyiv",
        width=30,
        height=3,
        bg='#B55E28', 
        fg='#3F2512', 
        )
    button.pack(padx=10, pady=50)
    clic_count +=1
    if clic_count == 2:
        window.destroy()
        

if __name__ == "__main__":
    window.geometry(window_size)
    button = tk.Button(
        text="press button", 
        activebackground="#E0B689",
        activeforeground="#261509",
        font=FONT,
        )
    button.pack(padx=10, pady=10)
    button.bind("<ButtonRelease-1>", button_on_clic)
    window.mainloop() 