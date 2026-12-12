# Задача 2 (4 б.). Обчислювач виразу. Створи проєкт для обчислення значення виразу y = b·(5·a − 2·b).
# 1. Запиши математичну модель: вхідні дані, результат, формула.
# 2. Розмісти у вікні підписані поля для введення a і b, кнопку «Обчислити» і напис для
# результату.
# 3. Створи обробник події Click, що обчислює y і виводить його в напис.
# 4. Перевір проєкт для a = 2, b = 3. Запиши, що з’явилося у вікні: y = 12


import tkinter as tk

def count(a, b):
    
    rezult = b * (5 * a - 2 * b)
    return rezult


clic_count = 0
FONT = ('Times New Roma', 15)
window = tk.Tk()
window.title("task111226")
window_size = '1000x500'

class uEntery():
    def __init__(self):
        self.entery = tk.Entry()
    
    @property
    def uInput(self):
        return float(self.entery.get())
    
    def pack(self, x=10, y=10):
        self.entery.pack(padx=x, pady=y)

def button_on_clic(event):
    button.configure(
        text="Calculate",
        bg='#B55E28', 
        fg='#3F2512', 
        )
    text2label = ''
    try:
        text2label= f'{count(a.uInput,b.uInput)}'
    except TypeError:
        text2label= 'ERROR!'
    finally:
        label.configure(
            text=text2label,
            )
    label.pack(padx=20,pady=10)
        

if __name__ == "__main__":
    window.geometry(window_size)
    button = tk.Button(
        text="press button", 
        activebackground="#E0B689",
        activeforeground="#261509",
        font=FONT,
        )
    a = uEntery()
    b = uEntery()
    label = tk.Label()
    labela = tk.Label()
    labelb = tk.Label()
    labela.configure(
        text="a =",
        )
    labelb.configure(
        text="b =",
        )
    labela.pack(padx=20,pady=10)
    a.pack(x=10, y=10)
    labelb.pack(padx=20,pady=10)
    b.pack(x=10, y=10)
    button.pack(padx=10, pady=10)
    button.bind("<ButtonRelease-1>", button_on_clic)
    window.mainloop() 