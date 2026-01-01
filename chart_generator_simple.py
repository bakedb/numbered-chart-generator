import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import random
import math

class SimpleChartGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Printable Chart Generator")
        self.root.geometry("500x600")
        
        # Default values
        self.grid_size = 10
        self.cell_size = 60
        self.show_numbers = tk.BooleanVar(value=True)
        self.randomize_numbers = tk.BooleanVar(value=True)
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="Chart Generator", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Grid size controls
        ttk.Label(main_frame, text="Grid Size:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.size_var = tk.IntVar(value=10)
        size_spinbox = ttk.Spinbox(main_frame, from_=2, to=20, textvariable=self.size_var, width=10)
        size_spinbox.grid(row=1, column=1, sticky=tk.W, pady=5)
        
        # Cell size controls
        ttk.Label(main_frame, text="Cell Size (pixels):").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.cell_size_var = tk.IntVar(value=60)
        cell_spinbox = ttk.Spinbox(main_frame, from_=30, to=150, textvariable=self.cell_size_var, width=10)
        cell_spinbox.grid(row=2, column=1, sticky=tk.W, pady=5)
        
        # Options
        ttk.Label(main_frame, text="Options:", font=("Arial", 12, "bold")).grid(row=3, column=0, columnspan=2, sticky=tk.W, pady=(20, 10))
        
        numbers_check = ttk.Checkbutton(main_frame, text="Show Numbers", variable=self.show_numbers)
        numbers_check.grid(row=4, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        random_check = ttk.Checkbutton(main_frame, text="Randomize Number Placement", variable=self.randomize_numbers)
        random_check.grid(row=5, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        # Generate button
        generate_btn = ttk.Button(main_frame, text="Generate Chart", command=self.generate_chart_window)
        generate_btn.grid(row=6, column=0, columnspan=2, pady=20)
        
        # Info label
        info_text = "Creates a printable grid chart with optional random numbers.\nDefault: 10x10 grid with numbers 1-100 randomly placed.\n\nNote: This version creates charts directly in the window.\nFor image export, install Pillow and use main.py"
        info_label = ttk.Label(main_frame, text=info_text, font=("Arial", 9), foreground="gray")
        info_label.grid(row=7, column=0, columnspan=2, pady=(20, 0))
        
    def generate_numbers(self):
        """Generate numbers for the grid"""
        grid_size = self.size_var.get()
        show_numbers = self.show_numbers.get()
        randomize = self.randomize_numbers.get()
        
        numbers = None
        if show_numbers:
            numbers = list(range(1, grid_size * grid_size + 1))
            if randomize:
                random.shuffle(numbers)
        
        return numbers
    
    def generate_chart_window(self):
        """Create a new window with the chart"""
        grid_size = self.size_var.get()
        cell_size = self.cell_size_var.get()
        numbers = self.generate_numbers()
        
        # Calculate required canvas size
        required_size = grid_size * cell_size + 40  # Add margin
        max_window_size = 800  # Maximum window dimension
        
        # Calculate scale factor if chart is too large
        scale_factor = 1.0
        if required_size > max_window_size:
            scale_factor = max_window_size / required_size
            scaled_cell_size = int(cell_size * scale_factor)
            scaled_size = grid_size * scaled_cell_size + 40
        else:
            scaled_cell_size = cell_size
            scaled_size = required_size
        
        # Create new window for the chart
        chart_window = tk.Toplevel(self.root)
        chart_window.title(f"Chart {grid_size}x{grid_size}" + (f" (scaled to {scale_factor:.0%})" if scale_factor < 1.0 else ""))
        
        # Create canvas with scaled or original size
        canvas = tk.Canvas(chart_window, width=scaled_size, height=scaled_size, bg='white')
        canvas.pack(padx=20, pady=20)
        
        # Draw grid with scaled dimensions
        margin = 20
        for row in range(grid_size):
            for col in range(grid_size):
                x = margin + col * scaled_cell_size
                y = margin + row * scaled_cell_size
                
                # Draw cell border
                canvas.create_rectangle(x, y, x + scaled_cell_size, y + scaled_cell_size, 
                                       outline='black', width=max(1, int(2 * scale_factor)), fill='white')
                
                # Add number if enabled
                if numbers:
                    number_index = row * grid_size + col
                    number = str(numbers[number_index])
                    
                    # Calculate font size based on scaled cell size
                    font_size = max(8, int(scaled_cell_size // 6))
                    
                    # Center text in cell
                    canvas.create_text(x + scaled_cell_size // 2, y + scaled_cell_size // 2,
                                      text=number, font=("Arial", font_size, "bold"),
                                      fill='black')
        
        # Add scaling info if scaled
        if scale_factor < 1.0:
            scale_info = f"Chart scaled to {scale_factor:.0%} to fit window\n"
            scale_info += f"Original size: {required_size}px, Display size: {scaled_size}px\n"
            scale_info += "For full resolution, install Pillow and use main.py"
            scale_label = ttk.Label(chart_window, text=scale_info, font=("Arial", 9), foreground="blue")
            scale_label.pack(pady=(0, 10))
        
        # Add instructions
        instructions = "You can:\n- Right-click to save as PostScript file\n- Use screenshot tool to capture\n- Install Pillow for image export"
        instruction_label = ttk.Label(chart_window, text=instructions, font=("Arial", 9))
        instruction_label.pack(pady=(0, 10))
        
        # Add save PostScript option
        save_ps_btn = ttk.Button(chart_window, text="Save as PostScript", 
                                command=lambda: self.save_postscript(canvas, chart_window))
        save_ps_btn.pack(pady=5)
    
    def save_postscript(self, canvas, window):
        """Save canvas as PostScript file"""
        try:
            file_path = filedialog.asksaveasfilename(
                defaultextension=".ps",
                filetypes=[
                    ("PostScript files", "*.ps"),
                    ("All files", "*.*")
                ],
                title="Save Chart As"
            )
            
            if file_path:
                canvas.postscript(file=file_path)
                messagebox.showinfo("Success", f"Chart saved to {file_path}\n\nNote: PostScript files can be converted to PDF using external tools.")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save chart: {str(e)}")

def main():
    root = tk.Tk()
    app = SimpleChartGenerator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
