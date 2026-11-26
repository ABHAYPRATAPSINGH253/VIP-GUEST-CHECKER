import tkinter as tk

# 1. Starting VIP List
vip_list = ["AARAV", "RIYA", "BHAVYANSHI", "BHARAT", "ABHAY"]

# 2. Function to check if the name is in the list
def check_vip():
    name = name_entry.get().strip().upper()  # Fixes spaces & lowercase letters!
    if name == "":
        result_label.config(text="PLEASE ENTER A NAME FIRST!", fg="orange")
    elif name in vip_list:
        result_label.config(text=f"YES, {name} IS INVITED!", fg="green")
    else:
        result_label.config(text=f"SORRY, {name} IS NOT INVITED.", fg="red")
    name_entry.delete(0, tk.END)  # Clears the box automatically for the next person

# 3. Extra Feature: Add a new person to the VIP list
def add_vip():
    new_name = name_entry.get().strip().upper()
    if new_name == "":
        result_label.config(text="TYPE A NAME TO ADD!", fg="orange")
    elif new_name in vip_list:
        result_label.config(text=f"{new_name} IS ALREADY ON THE LIST!", fg="blue")
    else:
        vip_list.append(new_name)
        result_label.config(text=f"ADDED {new_name} TO VIP LIST!", fg="purple")
        count_label.config(text=f"Total VIPs: {len(vip_list)}")
    name_entry.delete(0, tk.END)

# 4. Build the Window (GUI)
window = tk.Tk()
window.title("VIP Club Entry Checker")
window.geometry("400x280")

tk.Label(window, text="VIP CLUB CHECKER", font=("Arial", 16, "bold")).pack(pady=10)
tk.Label(window, text="Enter Guest Name:", font=("Arial", 11)).pack()

name_entry = tk.Entry(window, font=("Arial", 12), justify="center")
name_entry.pack(pady=5)

# Buttons
tk.Button(window, text="Check Invitation", command=check_vip, bg="lightgreen", font=("Arial", 10, "bold")).pack(pady=5)
tk.Button(window, text="Add to VIP List", command=add_vip, bg="lightblue", font=("Arial", 10)).pack(pady=5)

# Result & VIP Counter
result_label = tk.Label(window, text="", font=("Arial", 12, "bold"))
result_label.pack(pady=10)

count_label = tk.Label(window, text=f"Total VIPs: {len(vip_list)}", font=("Arial", 9), fg="gray")
count_label.pack()

# Keeps the window open (just like while True!)
window.mainloop()
