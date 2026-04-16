import tkinter 

# Create the main window
root = tkinter.Tk()  # Use tkinter.Tk() to initialize the main application window
root. mainloop ()
root. title ("joe black's clothing store")
root. geometry ("800*800")
root.title("Background Example")

# Change the background color
root.configure(bg="red")  # Set the background color to light blue

# Add a sample label
label = tkinter.Label(root, text="This is a red background!", bg="red", font=("Arial", 14))
label.pack(pady=20)  # Place the label inside the window with padding

# Run the main event loop
root.mainloop()  # Keeps the application window open


