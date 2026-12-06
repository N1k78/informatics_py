import tkinter as tk

clic_count = 0
FONT = ('Times New Roma', 15)
window = tk.Tk()
window.title("task071226")
window_size = '1000x200'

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