import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import random
import math
import json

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
        self.chart_data = None  # Store chart state for interactive editing
        self.canvas_items = {}  # Store canvas item IDs for updating
        self.fill_color = 'lightblue'  # Default fill color
        self.enhanced_fill_mode = tk.BooleanVar(value=False)  # Enhanced fill mode toggle
        self.color_labels = {}  # Store color labels: {color: label}
        self.available_colors = [
            'lightblue', 'lightgreen', 'yellow', 'pink', 'lightcoral', 'white',
            'lightgray', 'orange', 'lightyellow', 'lavender', 'cyan', 'magenta'
        ]
        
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
        
        # Enhanced fill mode
        enhanced_check = ttk.Checkbutton(main_frame, text="Enhanced Fill Mode", variable=self.enhanced_fill_mode,
                                        command=self.toggle_enhanced_mode)
        enhanced_check.grid(row=6, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        # Generate button
        generate_btn = ttk.Button(main_frame, text="Generate Chart", command=self.generate_chart_window)
        generate_btn.grid(row=7, column=0, columnspan=2, pady=10)
        
        # Load/Save buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=8, column=0, columnspan=2, pady=5)
        
        load_btn = ttk.Button(button_frame, text="Load Chart", command=self.load_chart)
        load_btn.pack(side=tk.LEFT, padx=5)
        
        save_json_btn = ttk.Button(button_frame, text="Save as JSON", command=self.save_json)
        save_json_btn.pack(side=tk.LEFT, padx=5)
        
        # Fill color selector (basic)
        self.basic_color_frame = ttk.Frame(main_frame)
        self.basic_color_frame.grid(row=9, column=0, columnspan=2, pady=5)
        
        ttk.Label(self.basic_color_frame, text="Fill Color:").pack(side=tk.LEFT, padx=5)
        self.color_var = tk.StringVar(value="lightblue")
        colors = ["lightblue", "lightgreen", "yellow", "pink", "lightcoral", "white"]
        self.color_combo = ttk.Combobox(self.basic_color_frame, textvariable=self.color_var, values=colors, width=15)
        self.color_combo.pack(side=tk.LEFT, padx=5)
        
        # Enhanced fill controls (hidden by default)
        self.enhanced_frame = ttk.Frame(main_frame)
        # Don't grid yet - will be shown when enhanced mode is enabled
        
        # Info label
        info_text = "Creates a printable grid chart with optional random numbers.\nDefault: 10x10 grid with numbers 1-100 randomly placed.\n\nClick squares to fill them, save/load as JSON.\nEnhanced mode adds color labels and hex selector."
        info_label = ttk.Label(main_frame, text=info_text, font=("Arial", 9), foreground="gray")
        info_label.grid(row=10, column=0, columnspan=2, pady=(20, 0))
        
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
    
    def toggle_enhanced_mode(self):
        """Toggle between basic and enhanced fill modes"""
        if self.enhanced_fill_mode.get():
            self.show_enhanced_controls()
        else:
            self.hide_enhanced_controls()
    
    def show_enhanced_controls(self):
        """Show enhanced fill controls"""
        self.basic_color_frame.grid_remove()
        self.enhanced_frame.grid(row=9, column=0, columnspan=2, pady=5)
        
        # Clear and recreate enhanced controls
        for widget in self.enhanced_frame.winfo_children():
            widget.destroy()
        
        # Color selector with more options
        color_row1 = ttk.Frame(self.enhanced_frame)
        color_row1.pack(pady=2)
        
        ttk.Label(color_row1, text="Quick Colors:").pack(side=tk.LEFT, padx=5)
        self.enhanced_color_var = tk.StringVar(value="lightblue")
        self.enhanced_color_combo = ttk.Combobox(color_row1, textvariable=self.enhanced_color_var, 
                                                values=self.available_colors, width=20)
        self.enhanced_color_combo.pack(side=tk.LEFT, padx=5)
        
        # Hex color input
        color_row2 = ttk.Frame(self.enhanced_frame)
        color_row2.pack(pady=2)
        
        ttk.Label(color_row2, text="Hex Color:").pack(side=tk.LEFT, padx=5)
        self.hex_color_var = tk.StringVar(value="#ADD8E6")
        hex_entry = ttk.Entry(color_row2, textvariable=self.hex_color_var, width=10)
        hex_entry.pack(side=tk.LEFT, padx=5)
        
        apply_hex_btn = ttk.Button(color_row2, text="Apply", command=self.apply_hex_color)
        apply_hex_btn.pack(side=tk.LEFT, padx=2)
        
        # Color label input
        label_row = ttk.Frame(self.enhanced_frame)
        label_row.pack(pady=2)
        
        ttk.Label(label_row, text="Color Label:").pack(side=tk.LEFT, padx=5)
        self.color_label_var = tk.StringVar(value="")
        label_entry = ttk.Entry(label_row, textvariable=self.color_label_var, width=20)
        label_entry.pack(side=tk.LEFT, padx=5)
        
        add_label_btn = ttk.Button(label_row, text="Add Label", command=self.add_color_label)
        add_label_btn.pack(side=tk.LEFT, padx=2)
        
        # Color legend button
        legend_row = ttk.Frame(self.enhanced_frame)
        legend_row.pack(pady=5)
        
        legend_btn = ttk.Button(legend_row, text="Show Color Legend", command=self.show_color_legend)
        legend_btn.pack()
    
    def hide_enhanced_controls(self):
        """Hide enhanced fill controls"""
        self.enhanced_frame.grid_remove()
        self.basic_color_frame.grid(row=9, column=0, columnspan=2, pady=5)
    
    def apply_hex_color(self):
        """Apply hex color as current fill color"""
        hex_color = self.hex_color_var.get().strip()
        if self.is_valid_hex(hex_color):
            self.enhanced_color_var.set(hex_color)
            self.color_var.set(hex_color)
        else:
            messagebox.showerror("Error", "Invalid hex color format. Use #RRGGBB format.")
    
    def is_valid_hex(self, hex_color):
        """Validate hex color format"""
        if len(hex_color) != 7 or not hex_color.startswith('#'):
            return False
        try:
            int(hex_color[1:], 16)
            return True
        except ValueError:
            return False
    
    def add_color_label(self):
        """Add label for current color"""
        color = self.enhanced_color_var.get()
        label = self.color_label_var.get().strip()
        
        if not label:
            messagebox.showwarning("Warning", "Please enter a label for the color.")
            return
        
        self.color_labels[color] = label
        messagebox.showinfo("Success", f"Added label '{label}' for color {color}")
        self.color_label_var.set("")
    
    def show_color_legend(self):
        """Show color legend window"""
        legend_window = tk.Toplevel(self.root)
        legend_window.title("Color Legend")
        legend_window.geometry("400x300")
        
        # Title
        title_label = ttk.Label(legend_window, text="Color Legend", font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        # Legend frame
        legend_frame = ttk.Frame(legend_window)
        legend_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        # Create scrollable frame
        canvas = tk.Canvas(legend_frame)
        scrollbar = ttk.Scrollbar(legend_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Display color labels
        if not self.color_labels:
            ttk.Label(scrollable_frame, text="No color labels defined yet.").pack(pady=20)
        else:
            for color, label in self.color_labels.items():
                color_frame = ttk.Frame(scrollable_frame)
                color_frame.pack(pady=5, padx=10, fill=tk.X)
                
                # Color preview
                color_preview = tk.Label(color_frame, width=4, bg=color, relief=tk.RAISED, borderwidth=2)
                color_preview.pack(side=tk.LEFT, padx=5)
                
                # Color name and label
                info_text = f"{color}: {label}"
                info_label = ttk.Label(color_frame, text=info_text)
                info_label.pack(side=tk.LEFT, padx=5)
                
                # Remove button
                remove_btn = ttk.Button(color_frame, text="Remove", 
                                       command=lambda c=color: self.remove_color_label(c, legend_window))
                remove_btn.pack(side=tk.RIGHT, padx=5)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Close button
        close_btn = ttk.Button(legend_window, text="Close", command=legend_window.destroy)
        close_btn.pack(pady=10)
    
    def remove_color_label(self, color, legend_window):
        """Remove color label"""
        if color in self.color_labels:
            del self.color_labels[color]
            # Refresh legend
            for widget in legend_window.winfo_children():
                widget.destroy()
            self.show_color_legend()
    
    def init_chart_data(self, grid_size):
        """Initialize chart data structure"""
        self.chart_data = {
            'grid_size': grid_size,
            'cell_size': self.cell_size_var.get(),
            'show_numbers': self.show_numbers.get(),
            'randomize_numbers': self.randomize_numbers.get(),
            'numbers': self.generate_numbers(),
            'filled_cells': {},  # Dictionary to track filled cells: {(row, col): color}
            'color_labels': self.color_labels.copy(),  # Store color labels
            'enhanced_mode': self.enhanced_fill_mode.get()  # Store mode setting
        }
    
    def on_cell_click(self, event, canvas, row, col, scaled_cell_size):
        """Handle cell click to toggle fill"""
        if not self.chart_data:
            return
        
        cell_key = (row, col)
        current_color = self.chart_data['filled_cells'].get(cell_key, 'white')
        
        # Get current fill color based on mode
        if self.enhanced_fill_mode.get():
            new_color = self.enhanced_color_var.get()
        else:
            new_color = self.color_var.get()
        
        # Toggle between white and selected color
        if current_color == 'white':
            self.chart_data['filled_cells'][cell_key] = new_color
            fill_color = new_color
        else:
            # Remove fill
            del self.chart_data['filled_cells'][cell_key]
            fill_color = 'white'
        
        # Update the specific cell
        margin = 20
        x = margin + col * scaled_cell_size
        y = margin + row * scaled_cell_size
        
        # Find and update the rectangle
        item_id = self.canvas_items.get(cell_key)
        if item_id:
            canvas.itemconfig(item_id, fill=fill_color)
    
    def save_json(self):
        """Save chart as JSON file"""
        if not self.chart_data:
            messagebox.showwarning("Warning", "No chart to save. Generate a chart first.")
            return
        
        try:
            file_path = filedialog.asksaveasfilename(
                defaultextension=".json",
                filetypes=[
                    ("JSON files", "*.json"),
                    ("All files", "*.*")
                ],
                title="Save Chart As JSON"
            )
            
            if file_path:
                with open(file_path, 'w') as f:
                    json.dump(self.chart_data, f, indent=2)
                messagebox.showinfo("Success", f"Chart saved to {file_path}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save chart: {str(e)}")
    
    def load_chart(self):
        """Load chart from JSON file"""
        try:
            file_path = filedialog.askopenfilename(
                filetypes=[
                    ("JSON files", "*.json"),
                    ("All files", "*.*")
                ],
                title="Load Chart from JSON"
            )
            
            if file_path:
                with open(file_path, 'r') as f:
                    self.chart_data = json.load(f)
                
                # Update UI with loaded settings
                self.size_var.set(self.chart_data['grid_size'])
                self.cell_size_var.set(self.chart_data['cell_size'])
                self.show_numbers.set(self.chart_data['show_numbers'])
                self.randomize_numbers.set(self.chart_data['randomize_numbers'])
                
                # Load color labels and enhanced mode
                self.color_labels = self.chart_data.get('color_labels', {})
                enhanced_mode = self.chart_data.get('enhanced_mode', False)
                self.enhanced_fill_mode.set(enhanced_mode)
                
                # Update UI mode
                if enhanced_mode:
                    self.show_enhanced_controls()
                else:
                    self.hide_enhanced_controls()
                
                # Display the loaded chart
                self.display_loaded_chart()
                messagebox.showinfo("Success", f"Chart loaded from {file_path}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load chart: {str(e)}")
    
    def display_loaded_chart(self):
        """Display a previously loaded chart"""
        if not self.chart_data:
            return
        
        grid_size = self.chart_data['grid_size']
        cell_size = self.chart_data['cell_size']
        
        # Calculate required canvas size
        required_size = grid_size * cell_size + 40
        max_window_size = 800
        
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
        chart_window.title(f"Loaded Chart {grid_size}x{grid_size}" + (f" (scaled to {scale_factor:.0%})" if scale_factor < 1.0 else ""))
        
        # Create canvas
        canvas = tk.Canvas(chart_window, width=scaled_size, height=scaled_size, bg='white')
        canvas.pack(padx=20, pady=20)
        
        # Clear canvas items
        self.canvas_items.clear()
        
        # Draw grid with loaded data
        margin = 20
        numbers = self.chart_data['numbers']
        
        for row in range(grid_size):
            for col in range(grid_size):
                x = margin + col * scaled_cell_size
                y = margin + row * scaled_cell_size
                
                # Get fill color from loaded data
                cell_key = (row, col)
                fill_color = self.chart_data['filled_cells'].get(cell_key, 'white')
                
                # Draw cell border
                rect_id = canvas.create_rectangle(x, y, x + scaled_cell_size, y + scaled_cell_size, 
                                                 outline='black', width=max(1, int(2 * scale_factor)), fill=fill_color)
                self.canvas_items[cell_key] = rect_id
                
                # Add number if enabled
                if numbers:
                    number_index = row * grid_size + col
                    number = str(numbers[number_index])
                    
                    # Calculate font size
                    font_size = max(8, int(scaled_cell_size // 6))
                    
                    # Center text in cell
                    canvas.create_text(x + scaled_cell_size // 2, y + scaled_cell_size // 2,
                                     text=number, font=("Arial", font_size, "bold"),
                                     fill='black')
        
        # Bind click events
        canvas.bind("<Button-1>", lambda e: self.on_cell_click(e, canvas, 
                                                              int((e.y - margin) // scaled_cell_size), 
                                                              int((e.x - margin) // scaled_cell_size), 
                                                              scaled_cell_size))
        
        # Add scaling info if scaled
        if scale_factor < 1.0:
            scale_info = f"Chart scaled to {scale_factor:.0%} to fit window\n"
            scale_info += f"Original size: {required_size}px, Display size: {scaled_size}px"
            scale_label = ttk.Label(chart_window, text=scale_info, font=("Arial", 9), foreground="blue")
            scale_label.pack(pady=(0, 10))
        
        # Add instructions
        instructions = "Click squares to fill/unfill them\nUse Save as JSON to preserve changes"
        instruction_label = ttk.Label(chart_window, text=instructions, font=("Arial", 9))
        instruction_label.pack(pady=(0, 10))
        
        # Add save buttons
        save_frame = ttk.Frame(chart_window)
        save_frame.pack(pady=5)
        
        save_json_btn = ttk.Button(save_frame, text="Save as JSON", command=self.save_json)
        save_json_btn.pack(side=tk.LEFT, padx=5)
        
        save_ps_btn = ttk.Button(save_frame, text="Save as PostScript", 
                                command=lambda: self.save_postscript(canvas, chart_window))
        save_ps_btn.pack(side=tk.LEFT, padx=5)
    
    def generate_chart_window(self):
        """Create a new window with the chart"""
        grid_size = self.size_var.get()
        cell_size = self.cell_size_var.get()
        
        # Initialize chart data
        self.init_chart_data(grid_size)
        numbers = self.chart_data['numbers']
        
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
        
        # Clear canvas items
        self.canvas_items.clear()
        
        # Draw grid with scaled dimensions
        margin = 20
        for row in range(grid_size):
            for col in range(grid_size):
                x = margin + col * scaled_cell_size
                y = margin + row * scaled_cell_size
                
                # Draw cell border
                rect_id = canvas.create_rectangle(x, y, x + scaled_cell_size, y + scaled_cell_size, 
                                                 outline='black', width=max(1, int(2 * scale_factor)), fill='white')
                self.canvas_items[(row, col)] = rect_id
                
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
        
        # Bind click events for interactive filling
        canvas.bind("<Button-1>", lambda e: self.on_cell_click(e, canvas, 
                                                              int((e.y - margin) // scaled_cell_size), 
                                                              int((e.x - margin) // scaled_cell_size), 
                                                              scaled_cell_size))
        
        # Add scaling info if scaled
        if scale_factor < 1.0:
            scale_info = f"Chart scaled to {scale_factor:.0%} to fit window\n"
            scale_info += f"Original size: {required_size}px, Display size: {scaled_size}px\n"
            scale_info += "For full resolution, install Pillow and use main.py"
            scale_label = ttk.Label(chart_window, text=scale_info, font=("Arial", 9), foreground="blue")
            scale_label.pack(pady=(0, 10))
        
        # Add instructions
        instructions = "Click squares to fill/unfill them\nUse Save as JSON to preserve changes"
        instruction_label = ttk.Label(chart_window, text=instructions, font=("Arial", 9))
        instruction_label.pack(pady=(0, 10))
        
        # Add save buttons
        save_frame = ttk.Frame(chart_window)
        save_frame.pack(pady=5)
        
        save_json_btn = ttk.Button(save_frame, text="Save as JSON", command=self.save_json)
        save_json_btn.pack(side=tk.LEFT, padx=5)
        
        save_ps_btn = ttk.Button(save_frame, text="Save as PostScript", 
                                command=lambda: self.save_postscript(canvas, chart_window))
        save_ps_btn.pack(side=tk.LEFT, padx=5)
    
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
