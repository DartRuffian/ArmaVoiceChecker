import tkinter as tk
from App import App


def main():
    root = tk.Tk()
    root.title("ArmaVoiceChecker")
    root.geometry("500x300")
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
