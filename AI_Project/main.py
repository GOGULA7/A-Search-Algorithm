import tkinter as tk
from tkinter import messagebox
from astar import astar_search


def run_algorithm():
    try:
        weights = list(map(int, entry_weights.get().split()))

        result = astar_search(weights)

        total = sum(weights)
        target = total / 2

        label_total.config(text=f"Total Weight: {total}")
        label_target.config(text=f"Target Value (a/2): {target}")
        label_result.config(text=f"Best Combination: {result}")
        label_sum.config(text=f"Final Sum: {sum(result)}")

    except Exception as e:
        messagebox.showerror("Error", "Please enter valid numbers.")


# Create window
root = tk.Tk()
root.title("A* Weight Balancing Project")
root.geometry("500x400")

title = tk.Label(root, text="A* Weight Balancing Algorithm", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Input
frame_input = tk.Frame(root)
frame_input.pack(pady=10)

label_input = tk.Label(frame_input, text="Enter Weights:")
label_input.pack()

entry_weights = tk.Entry(frame_input, width=30)
entry_weights.pack()

# Button
run_button = tk.Button(root, text="Run Algorithm", command=run_algorithm)
run_button.pack(pady=10)

# Results
frame_output = tk.Frame(root)
frame_output.pack(pady=20)

label_total = tk.Label(frame_output, text="Total Weight:")
label_total.pack()

label_target = tk.Label(frame_output, text="Target Value:")
label_target.pack()

label_result = tk.Label(frame_output, text="Best Combination:")
label_result.pack()

label_sum = tk.Label(frame_output, text="Final Sum:")
label_sum.pack()

# Run GUI
root.mainloop()