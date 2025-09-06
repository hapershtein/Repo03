import tkinter as tk
from tkinter import ttk
import math

class Calculator:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Advanced Calculator")
        self.window.geometry("400x600")
        self.window.configure(bg='#2c2c2c')
        self.window.resizable(False, False)
        
        # Variables
        self.equation = tk.StringVar()
        self.result = tk.StringVar()
        self.equation.set("0")
        self.result.set("")
        
        self.create_widgets()
        
    def create_widgets(self):
        # Main frame
        main_frame = tk.Frame(self.window, bg='#2c2c2c', padx=10, pady=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Display frame
        display_frame = tk.Frame(main_frame, bg='#1a1a1a', bd=2, relief=tk.RAISED)
        display_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Result display
        result_label = tk.Label(
            display_frame, 
            textvariable=self.result,
            font=('Arial', 12),
            bg='#1a1a1a',
            fg='#888888',
            anchor='e',
            padx=15,
            pady=5
        )
        result_label.pack(fill=tk.X, pady=(10, 0))
        
        # Main display
        display_label = tk.Label(
            display_frame,
            textvariable=self.equation,
            font=('Arial', 24, 'bold'),
            bg='#1a1a1a',
            fg='white',
            anchor='e',
            padx=15,
            pady=5
        )
        display_label.pack(fill=tk.X, pady=(0, 15))
        
        # Buttons frame
        buttons_frame = tk.Frame(main_frame, bg='#2c2c2c')
        buttons_frame.pack(fill=tk.BOTH, expand=True)
        
        # Button style configuration
        button_style = {
            'font': ('Arial', 16, 'bold'),
            'bd': 0,
            'relief': tk.FLAT,
            'cursor': 'hand2'
        }
        
        # Button colors
        number_color = '#404040'
        operator_color = '#ff9500'
        function_color = '#505050'
        clear_color = '#ff6b6b'
        
        # Button layout
        buttons = [
            # Row 1
            [('C', clear_color, self.clear), ('CE', function_color, self.clear_entry), 
             ('⌫', function_color, self.backspace), ('÷', operator_color, lambda: self.add_to_equation('/'))],
            # Row 2
            [('√', function_color, self.square_root), ('x²', function_color, self.square), 
             ('1/x', function_color, self.reciprocal), ('×', operator_color, lambda: self.add_to_equation('*'))],
            # Row 3
            [('7', number_color, lambda: self.add_to_equation('7')), ('8', number_color, lambda: self.add_to_equation('8')), 
             ('9', number_color, lambda: self.add_to_equation('9')), ('-', operator_color, lambda: self.add_to_equation('-'))],
            # Row 4
            [('4', number_color, lambda: self.add_to_equation('4')), ('5', number_color, lambda: self.add_to_equation('5')), 
             ('6', number_color, lambda: self.add_to_equation('6')), ('+', operator_color, lambda: self.add_to_equation('+'))],
            # Row 5
            [('1', number_color, lambda: self.add_to_equation('1')), ('2', number_color, lambda: self.add_to_equation('2')), 
             ('3', number_color, lambda: self.add_to_equation('3')), ('=', operator_color, self.calculate)],
            # Row 6
            [('±', function_color, self.toggle_sign), ('0', number_color, lambda: self.add_to_equation('0')), 
             ('.', number_color, lambda: self.add_to_equation('.')), ('', '', None)]
        ]
        
        # Create buttons
        for i, row in enumerate(buttons):
            for j, (text, color, command) in enumerate(row):
                if text:  # Skip empty cells
                    btn = tk.Button(
                        buttons_frame,
                        text=text,
                        bg=color,
                        fg='white',
                        activebackground=self.lighten_color(color),
                        activeforeground='white',
                        command=command,
                        **button_style
                    )
                    
                    # Special sizing for equals button
                    if text == '=':
                        btn.grid(row=i, column=j, rowspan=2, sticky='nsew', padx=2, pady=2)
                    else:
                        btn.grid(row=i, column=j, sticky='nsew', padx=2, pady=2)
                    
                    # Hover effects
                    btn.bind("<Enter>", lambda e, b=btn, c=color: b.config(bg=self.lighten_color(c)))
                    btn.bind("<Leave>", lambda e, b=btn, c=color: b.config(bg=c))
        
        # Configure grid weights
        for i in range(6):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            buttons_frame.grid_columnconfigure(j, weight=1)
            
        # Keyboard bindings
        self.window.bind('<Key>', self.key_press)
        self.window.bind('<Return>', lambda e: self.calculate())
        self.window.bind('<Escape>', lambda e: self.clear())
        self.window.focus_set()
    
    def lighten_color(self, color):
        """Lighten a hex color for hover effect"""
        color = color.lstrip('#')
        rgb = tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
        rgb = tuple(min(255, int(c * 1.2)) for c in rgb)
        return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"
    
    def key_press(self, event):
        """Handle keyboard input"""
        key = event.char
        if key.isdigit() or key in '+-*/.':
            if key == '*':
                self.add_to_equation('×')
            elif key == '/':
                self.add_to_equation('÷')
            else:
                self.add_to_equation(key)
        elif event.keysym == 'BackSpace':
            self.backspace()
        elif event.keysym == 'Delete':
            self.clear()
    
    def add_to_equation(self, value):
        """Add value to the equation"""
        current = self.equation.get()
        if current == "0" or current == "Error":
            if value in '+-×÷':
                self.equation.set("0" + value)
            else:
                self.equation.set(value)
        else:
            self.equation.set(current + str(value))
    
    def clear(self):
        """Clear everything"""
        self.equation.set("0")
        self.result.set("")
    
    def clear_entry(self):
        """Clear current entry"""
        self.equation.set("0")
    
    def backspace(self):
        """Remove last character"""
        current = self.equation.get()
        if len(current) > 1:
            self.equation.set(current[:-1])
        else:
            self.equation.set("0")
    
    def toggle_sign(self):
        """Toggle positive/negative sign"""
        current = self.equation.get()
        try:
            if current.startswith('-'):
                self.equation.set(current[1:])
            elif current != "0":
                self.equation.set('-' + current)
        except:
            pass
    
    def square_root(self):
        """Calculate square root"""
        try:
            current = self.equation.get()
            # Replace display symbols with Python operators
            current = current.replace('×', '*').replace('÷', '/')
            value = eval(current)
            if value < 0:
                self.equation.set("Error")
            else:
                result = math.sqrt(value)
                self.equation.set(str(result))
        except:
            self.equation.set("Error")
    
    def square(self):
        """Calculate square"""
        try:
            current = self.equation.get()
            current = current.replace('×', '*').replace('÷', '/')
            value = eval(current)
            result = value ** 2
            self.equation.set(str(result))
        except:
            self.equation.set("Error")
    
    def reciprocal(self):
        """Calculate reciprocal (1/x)"""
        try:
            current = self.equation.get()
            current = current.replace('×', '*').replace('÷', '/')
            value = eval(current)
            if value == 0:
                self.equation.set("Error")
            else:
                result = 1 / value
                self.equation.set(str(result))
        except:
            self.equation.set("Error")
    
    def calculate(self):
        """Calculate the final result"""
        try:
            current = self.equation.get()
            # Show the equation in result display
            self.result.set(current + " =")
            
            # Replace display symbols with Python operators
            expression = current.replace('×', '*').replace('÷', '/')
            
            # Evaluate the expression
            result = eval(expression)
            
            # Format the result
            if result == int(result):
                self.equation.set(str(int(result)))
            else:
                # Round to avoid floating point precision issues
                self.equation.set(str(round(result, 10)))
                
        except ZeroDivisionError:
            self.equation.set("Cannot divide by zero")
            self.result.set("")
        except:
            self.equation.set("Error")
            self.result.set("")
    
    def run(self):
        """Start the calculator"""
        self.window.mainloop()

# Create and run the calculator
if __name__ == "__main__":
    calc = Calculator()
    calc.run()