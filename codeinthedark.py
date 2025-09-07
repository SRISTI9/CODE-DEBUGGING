import tkinter as tk
from tkinter import messagebox
import re
import time
import random

class DebuggingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Code Debugging Game")
        self.root.attributes('-fullscreen', True)
        self.root.configure(bg="#f0f0f0")

        self.current_index = 0
        self.score = 0  
        self.start_time = time.time()  # Start timer

        # Scoreboard (Top-right corner)
        self.score_label = tk.Label(root, text=f"Score: {self.score}", font=("Arial", 16, "bold"), fg="blue", bg="#f0f0f0")
        self.score_label.place(relx=0.95, rely=0.02, anchor="ne")

        # Timer Label (Top-left corner)
        self.timer_label = tk.Label(root, text="Time: 0s", font=("Arial", 16, "bold"), fg="black", bg="#f0f0f0")
        self.timer_label.place(relx=0.05, rely=0.02, anchor="nw")
        self.update_timer()


        # Reveal Counter
        self.reveal_label = tk.Label(root, text="Reveals Left: 3", font=("Arial", 14), bg="#f0f0f0")
        self.reveal_label.pack()

        # Buttons Frame
        self.button_frame = tk.Frame(root, bg="#f0f0f0")
        self.button_frame.pack(pady=5)

        self.reveal_button = tk.Button(self.button_frame, text="Reveal Code", command=self.reveal_code, width=15, bg="orange", font=("Arial", 12, "bold"))
        self.reveal_button.grid(row=0, column=0, padx=10, pady=5)

        self.skip_button = tk.Button(self.button_frame, text="Skip", command=self.next_bug, width=15, bg="red", fg="white", font=("Arial", 12, "bold"))
        self.skip_button.grid(row=0, column=1, padx=10, pady=5)

        # Code Display Area
        self.code_text = tk.Text(root, width=100, height=12, font=("Courier", 14))
        self.code_text.pack(pady=10, padx=20)
        self.code_text.bind("<Control-c>", lambda e: "break")  # Disable Copy
        self.code_text.bind("<Control-v>", lambda e: "break")  # Disable Paste
        self.code_text.bind("<Button-3>", lambda e: "break")  # Disable Right Click

        # Run Button
        self.run_button = tk.Button(root, text="Check Fix & Run", command=self.check_fix, bg="blue", fg="white", font=("Arial", 14, "bold"), width=20)
        self.run_button.pack(pady=10)

        # Exit Button
        self.exit_button = tk.Button(root, text="Exit Fullscreen", command=self.exit_fullscreen, bg="gray", fg="white", font=("Arial", 12), width=15)
        self.exit_button.pack(pady=10)

        self.buggy_programs = random.sample([
    {
        "code": "def find_first_last(arr, x):\n"
                "    first = -1\n"
                "    last = -1\n\n"
                "    for i in range(len(arr)):\n"
                "        if arr[i] == x:\n"
                "            if first == -1:\n"
                "                first = i\n"
                "            last = i\n\n"
                "    return first, last\n\n"
                "# Hardcoded array and value\n"
                "arr = [2, 3, 5, 3, 7, 3, 8]\n"
                "X = 3\n\n"
                "# Intentional error: Using `x` instead of `X`\n"
                "result = find_first_last(arr, x)\n\n"
                "print(result[0], result[1])",
        "error": "NameError: name 'x' is not defined",
        "fix": "result = find_first_last(arr, X)"
    },
    {
        "code": "def find_unique_elements(arr):\n"
                "    unique_elements = []\n\n"
                "    for i in range(len(arr)):\n"
                "        is_duplicate = False\n\n"
                "        for j in range(len(arr)):\n"
                "            if i != j and arr[i] == arr[j]:\n"
                "                is_duplicate = True\n"
                "                break\n\n"
                "        if not is_duplicate:\n"
                "            unique_elements.append(arr[i])\n\n"
                "    return unique_elements\n\n"
                "# Hardcoded list\n"
                "arr = [4, 5, 9, 4, 9, 2, 7]\n\n"
                "# Intentional error: Using `arr()` instead of `arr`\n"
                "result = find_unique_elements(arr())\n\n"
                "print(\"Unique elements:\", \" \".join(map(str, result)))",
        "error": "TypeError: 'list' object is not callable",
        "fix": "result = find_unique_elements(arr)"
    },
    {
        "code": "def matrix_addition(mat1, mat2):\n"
                "    n = len(mat1)\n"
                "    m = len(mat1[0])\n"
                "    result = [[0] * m for _ in range(n)]\n\n"
                "    for i in range(n + 1):  # Error: Accessing out-of-bounds index\n"
                "        for j in range(m):\n"
                "            result[i][j] = mat1[i][j] + mat2[i][j]\n\n"
                "    return result",
        "error": "IndexError: list index out of range",
        "fix": "for i in range(n):"
    },
    {
        "code": "def lower_triangle_sum(matrix):\n"
                "    n = len(matrix)\n"
                "    total = 0\n\n"
                "    for i in range(n):\n"
                "        for j in range(i + 2):  # Error: Accessing out-of-bounds index\n"
                "            total += matrix[i][j]\n\n"
                "    return total",
        "error": "IndexError: list index out of range",
        "fix": "for j in range(i + 1):"
    },
    {
        "code": "def reverse_number(n):\n"
                "    rev = \"\"\n"
                "    while n != 0:\n"
                "        rem = n % 10\n"
                "        rev = rev + rem  # Error: Trying to concatenate int to str\n"
                "        n //= 10\n"
                "    return int(rev)",
        "error": "TypeError: can only concatenate str (not 'int') to str",
        "fix": "rev = rev + str(rem)"
    },
    {
        "code": "def power(a, b):\n"
                "    res = 1\n"
                "    for i in range(b):\n"
                "        res *= a\n"
                "    return result  # Error: `result` is not defined (should be `res`)",
        "error": "NameError: name 'result' is not defined",
        "fix": "return res"
    },
    {
        "code": "def find_maximum(arr):\n"
                "    max_value = arr[0]\n"
                "    for i in range(len(arr) + 1):  # Error: Loop goes out of bounds\n"
                "        if arr[i] > max_value:\n"
                "            max_value = arr[i]\n"
                "    return max_value",
        "error": "IndexError: list index out of range",
        "fix": "for i in range(len(arr)):"
    },
    {
        "code": "def sum_odd_even(arr):\n"
                "    oddsum, evensum = 0, 0\n"
                "    for i in range(len(arr)):\n"
                "        if arr[i] % 2 == 0:\n"
                "            evensum += arr[i]\n"
                "        else:\n"
                "            oddsum += arr[i]\n\n"
                "    return oddsum + \" \" + evensum  # Error: Trying to concatenate int and str",
        "error": "TypeError: can only concatenate str (not 'int') to str",
        "fix": "return str(oddsum) + \" \" + str(evensum)"
    },
    {
        "code": "def find_duplicate(arr):\n"
                "    for i in range(len(arr)):\n"
                "        for j in range(i + 1, len(arr)):\n"
                "            if arr[i] == arr[j]:\n"
                "                dup = arr[i]  # Error: `dup` may never be assigned if no duplicate exists\n"
                "    return dup",
        "error": "UnboundLocalError: local variable 'dup' referenced before assignment",
        "fix": "Initialize `dup = -1` before the loop"
    },
    {
        "code": "def factorial(n):\n"
                "    for i in range(1, n + 1):\n"
                "        fact *= i  # Error: `fact` is not initialized before use\n"
                "    return fact",
        "error": "UnboundLocalError: local variable 'fact' referenced before assignment",
        "fix": "Initialize `fact = 1` before the loop"
    },
    {
        "code": "def fibonacci(n):\n"
                "    if n == 0:\n"
                "        return 0\n"
                "    if n == 1:\n"
                "        return 1\n\n"
                "    a, b = 0, 1\n"
                "    for i in range(2, n + 1):\n"
                "        fib = a + b\n"
                "        a = b\n"
                "        b = fib\n\n"
                "    return fib_value  # Error: `fib_value` is not defined (should be `fib`)",
        "error": "NameError: name 'fib_value' is not defined",
        "fix": "return fib"
    },
    {
        "code": "def row_sums(matrix):\n"
                "    result = []\n"
                "    for i in range(len(matrix)):\n"
                "        sum_row = 0\n"
                "        for j in range(len(matrix[i]) + 1):  # Error: Accessing out-of-bounds index\n"
                "            sum_row += matrix[i][j]\n"
                "        result.append(sum_row)\n"
                "    return result\n\n"
                "# Example matrix (without user input)\n"
                "matrix = [\n"
                "    [1, 2, 3],\n"
                "    [4, 5, 6],\n"
                "    [7, 8, 9]\n"
                "]\n\n"
                "# Calling the function (will raise an IndexError)\n"
                "print(row_sums(matrix))",
        "error": "IndexError: list index out of range",
        "fix": "for j in range(len(matrix[i])):"
    },
    {
        "code": "def column_sums(matrix):\n"
                "    result = []\n"
                "    for j in range(len(matrix[0])):\n"
                "        sum_col = 0\n"
                "        for i in range(len(matrix) + 1):  # Error: Accessing out-of-bounds index\n"
                "            sum_col += matrix[i][j]\n"
                "        result.append(sum_col)\n"
                "    return result\n\n"
                "# Example matrix (without user input)\n"
                "matrix = [\n"
                "    [1, 2, 3],\n"
                "    [4, 5, 6],\n"
                "    [7, 8, 9]\n"
                "]\n\n"
                "# Calling the function (will raise an IndexError)\n"
                "print(column_sums(matrix))",
        "error": "IndexError: list index out of range",
        "fix": "for i in range(len(matrix)):"
    }
], 3)

        self.load_bug()

    def update_timer(self):
        elapsed_time = int(time.time() - self.start_time)
        minutes = elapsed_time // 60
        seconds = elapsed_time % 60
        self.timer_label.config(text=f"Time: {minutes:02d}:{seconds:02d}")
        self.root.after(1000, self.update_timer)  # Update every second

    def load_bug(self):
        if self.current_index >= len(self.buggy_programs):
            total_time = int(time.time() - self.start_time)
            messagebox.showinfo("Game Over", f"🎉 You've completed all debugging challenges!\nTotal Time: {total_time} seconds")
            self.root.quit()
            return

        bug = self.buggy_programs[self.current_index]
        
        # Removed error label update (self.error_label.config(...))
        
        self.reveals_left = 3
        self.reveal_label.config(text=f"Reveals Left: {self.reveals_left}")
        self.reveal_button.config(state="normal")
        
        # Display the buggy code
        self.code_text.config(state="normal")
        self.code_text.delete(1.0, tk.END)
        self.code_text.insert(tk.END, bug["code"])
        self.code_text.config(state="disabled")

        # Start individual question timer (40 sec)
        self.question_start_time = time.time()
        self.start_question_timer()

    def start_question_timer(self):
        elapsed = int(time.time() - self.question_start_time)
        remaining = 10 - elapsed  # Change 40 to 10 for testing (Set it back to 40 when needed)
        
        if remaining <= 0:
            # Disable editing and clear code after time is up
            self.code_text.config(state="normal")
            self.code_text.delete(1.0, tk.END)
            self.code_text.insert(tk.END, "#Type only the errored part here...")
            self.code_text.config(state="normal")  # Allow typing only the errored part
            
        else:
            self.root.after(1000, self.start_question_timer)  # Update every second


    def check_fix(self):
        player_fix = self.code_text.get(1.0, tk.END).strip()
        correct_fix = self.buggy_programs[self.current_index]["fix"].strip()
        
        # Normalize spaces and remove case sensitivity
        normalized_player_fix = " ".join(player_fix.split())
        normalized_correct_fix = " ".join(correct_fix.split())

        if normalized_player_fix == normalized_correct_fix:
            self.score += 10  
            self.score_label.config(text=f"Score: {self.score}")  
            messagebox.showinfo("Success", "🎉 Correct fix! Moving to next bug.")
            self.current_index += 1
            self.load_bug()
        else:
            messagebox.showerror("Incorrect", "❌ Incorrect fix. Try again!")



    def reveal_code(self):
        if self.reveals_left > 0:
            self.code_text.config(state="normal")
            self.code_text.delete(1.0, tk.END)
            self.code_text.insert(tk.END, self.buggy_programs[self.current_index]["code"])
            self.code_text.config(state="disabled")
            self.reveals_left -= 1
            self.reveal_label.config(text=f"Reveals Left: {self.reveals_left}")
            if self.reveals_left == 0:
                self.reveal_button.config(state="disabled")
            
            # Reset the question timer to ensure it disappears 40 seconds after revealing
            self.question_start_time = time.time()
            self.start_question_timer()
        else:
            messagebox.showwarning("No Reveals Left", "❌ No more reveals available!")

    def clear_code(self):
        self.code_text.config(state="normal")  
        self.code_text.delete(1.0, tk.END)  
        self.code_text.insert(tk.END, "Type only the errored part here...")  
        self.code_text.config(state="normal")  

    def next_bug(self):
        self.current_index += 1
        self.load_bug()

    def exit_fullscreen(self):
        self.root.attributes('-fullscreen', False)

root = tk.Tk()
app = DebuggingGame(root)
root.mainloop()