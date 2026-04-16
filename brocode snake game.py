# Python Tkinter Random Number Generator

from tkinter import*
import random

# Function to generate and display a random number
def show_random_number():
    number = random.randint(1, 100)  # Generate a random number between 1 and 100
    result_label.config(text=f"Random Number: {number}")  # Update the label with the number

# Create main application window
window = Tk()
window.title("Random Number Generator")
window.geometry("400x200")  # Set window size
window.resizable(False, False)  # Disable window resizing

# Label to provide instructions
instruction_label = Label(window, 
                          text="Click the button to generate a random number!", 
                          font=("Arial", 12), wraplength=350, justify="center")
instruction_label.pack(pady=20)

# Label to display the generated number
result_label = Label(window, text="", font=("Arial", 16, "bold"), fg="blue")
result_label.pack(pady=10)

# Button to generate random numbers
generate_button = Button(window, text="Generate Random Number", 
                         command=show_random_number, font=("Arial", 12), bg="lightgreen")
generate_button.pack(pady=10)

# Run the Tkinter event loop
window.mainloop()