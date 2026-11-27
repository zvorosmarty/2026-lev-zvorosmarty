import tkinter as tk
from felulet import VZMuholdFelulet

def main():
    root = tk.Tk()
    app = VZMuholdFelulet(root)
    app.root.mainloop()

if __name__ == "__main__":
    main()

