import tkinter as tk

def main():
    # Create the main application window
    window = tk.Tk()
    window.title("Simple GUI")
    window.geometry("300x200")

    # Create a label widget with a message
    label = tk.Label(window, text="Hello, GUI World!", font=("Arial", 16))
    label.pack(pady=40)

    # Start the GUI event loop to display the window
    window.mainloop()

if __name__ == "__main__":
    main()
