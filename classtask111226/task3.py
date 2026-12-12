# Задача 3 (5 б.). Решта Тараса. Тато дав Тарасові певну суму грошей і попросив купити 
# 300 г сиру, 
# 3 пляшки води і 
# батон. 
# Створи проєкт, який обчислює, скільки грошей залишиться в Тараса.

# 1. Запиши математичну модель: які величини вводимо (
# суму грошей, 
# ціну 1 кг сиру, 
# ціну пляшки води, 
# ціну батона), 
# як їх позначаємо і за якою формулою рахуємо решту. 

# Зверни увагу: ціна сиру дана за 1 кг, а купують 300 г.

# 2. Розмісти у вікні підписані поля, кнопку і напис для результату.
# 3. Створи обробник події Click, що обчислює і виводить решту.
# 4. Перевір проєкт для даних: сума 250 грн, сир 320 грн/кг, вода 18 грн, батон 35 грн. Решта: 65 грн

print("start")

import tkinter as tk

CHEEZE_COUNT = 0.3
WATER_COUNT = 3
BREAD_COUNT = 1

def count(money_amount, cheeze_price, bread_price, water_price):
    rezult = money_amount - (cheeze_price*CHEEZE_COUNT + bread_price*WATER_COUNT + water_price*BREAD_COUNT)
    return rezult


clic_count = 0
FONT = ('Times New Roma', 15)
window = tk.Tk()
window.title("task3")
window_size = '480x560'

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
        text="Порахувати",
        bg='#B55E28', 
        fg='#3F2512', 
        )
    text2label = ''
    try:
        text2label= f'{
            count(
                money.uInput,
                cheeze.uInput,
                water.uInput,
                bread.uInput
                )
            }'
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
    label = tk.Label()
    
    money = uEntery()
    labelmoney = tk.Label()
    labelmoney.configure(
        text="сума грошей",
        )
    labelmoney.pack(padx=20,pady=10)
    money.pack(x=10, y=10)
    
    cheeze = uEntery()
    labelcheeze = tk.Label()
    labelcheeze.configure(
        text="ціна 1 кг сиру",
        )
    labelcheeze.pack(padx=20,pady=10)
    cheeze.pack(x=10, y=10)
    
    water = uEntery()
    labelwater = tk.Label()
    labelwater.configure(
        text="ціна пляшки води",
        )
    labelwater.pack(padx=20,pady=10)
    water.pack(x=10, y=10)
    
    bread = uEntery()
    labelbread = tk.Label()
    labelbread.configure(
        text="ціна батона",
        )
    labelbread.pack(padx=20,pady=10)
    bread.pack(x=10, y=10)
    
    button.pack(padx=10, pady=10)
    button.pack(padx=10, pady=10)
    button.bind("<ButtonRelease-1>", button_on_clic)
    window.mainloop() 