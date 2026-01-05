import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageDraw, ImageFont
import random
import os

class ChartGenerator:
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
        
        # Preview button
        preview_btn = ttk.Button(main_frame, text="Preview Chart", command=self.preview_chart)
        preview_btn.grid(row=6, column=0, columnspan=2, pady=20)
        
        # Save button
        save_btn = ttk.Button(main_frame, text="Save as Image", command=self.save_chart)
        save_btn.grid(row=7, column=0, columnspan=2, pady=5)
        
        # Info label
        info_text = "Creates a printable grid chart with optional random numbers.\nDefault: 10x10 grid with numbers 1-100 randomly placed."
        info_label = ttk.Label(main_frame, text=info_text, font=("Arial", 9), foreground="gray")
        info_label.grid(row=8, column=0, columnspan=2, pady=(20, 0))
        
    def generate_chart(self):
        """Generate the chart image"""
        grid_size = self.size_var.get()
        cell_size = self.cell_size_var.get()
        show_numbers = self.show_numbers.get()
        randomize = self.randomize_numbers.get()
        
        # Calculate canvas size
        canvas_size = grid_size * cell_size
        margin = 20
        total_size = canvas_size + (2 * margin)
        
        # Create image
        img = Image.new('RGB', (total_size, total_size), 'white')
        draw = ImageDraw.Draw(img)
        
        # Generate numbers if needed
        numbers = None
        if show_numbers:
            numbers = list(range(1, grid_size * grid_size + 1))
            if randomize:
                random.shuffle(numbers)
        
        # Draw grid
        for row in range(grid_size):
            for col in range(grid_size):
                x = margin + col * cell_size
                y = margin + row * cell_size
                
                # Draw cell border
                draw.rectangle([x, y, x + cell_size, y + cell_size], outline='black', width=2)
                
                # Add number if enabled
                if show_numbers and numbers:
                    number_index = row * grid_size + col
                    number = str(numbers[number_index])
                    
                    # Calculate font size based on cell size
                    font_size = max(12, cell_size // 4)
                    try:
                        font = ImageFont.truetype("arial.ttf", font_size)
                    except:
                        font = ImageFont.load_default()
                    
                    # Calculate text position (centered)
                    bbox = draw.textbbox((0, 0), number, font=font)
                    text_width = bbox[2] - bbox[0]
                    text_height = bbox[3] - bbox[1]
                    
                    text_x = x + (cell_size - text_width) // 2
                    text_y = y + (cell_size - text_height) // 2
                    
                    draw.text((text_x, text_y), number, fill='black', font=font)
        
        return img
    
    def preview_chart(self):
        """Show a preview of the chart"""
        try:
            img = self.generate_chart()
            
            # Create preview window
            preview_window = tk.Toplevel(self.root)
            preview_window.title("Chart Preview")
            
            # Calculate scaling if image is too large
            max_display_size = 600  # Increased from 400 for better preview
            scale_factor = 1.0
            display_img = img.copy()
            
            if img.width > max_display_size or img.height > max_display_size:
                scale_factor = min(max_display_size / img.width, max_display_size / img.height)
                new_width = int(img.width * scale_factor)
                new_height = int(img.height * scale_factor)
                display_img.thumbnail((new_width, new_height))
            
            # Convert to PhotoImage
            import tkinter as tk
            photo = tk.PhotoImage(data=display_img.tobytes())
            
            # Create label with image
            label = tk.Label(preview_window, image=photo)
            label.image = photo  # Keep a reference
            label.pack(padx=20, pady=20)
            
            # Add info
            info_text = f"Grid: {self.size_var.get()}x{self.size_var.get()}\n"
            info_text += f"Cell Size: {self.cell_size_var.get()}px\n"
            info_text += f"Original Size: {img.width}x{img.height}px"
            
            if scale_factor < 1.0:
                info_text += f"\nDisplay Size: {display_img.width}x{display_img.height}px (scaled to {scale_factor:.0%})"
            
            info_label = ttk.Label(preview_window, text=info_text)
            info_label.pack(pady=(0, 20))
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate preview: {str(e)}")
    
    def save_chart(self):
        """Save the chart as an image file"""
        try:
            img = self.generate_chart()
            
            # Ask for save location
            file_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[
                    ("PNG files", "*.png"),
                    ("JPEG files", "*.jpg"),
                    ("All files", "*.*")
                ],
                title="Save Chart As"
            )
            
            if file_path:
                img.save(file_path)
                messagebox.showinfo("Success", f"Chart saved to {file_path}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save chart: {str(e)}")

def main():
    root = tk.Tk()
    app = ChartGenerator(root)
    root.mainloop()

if __name__ == "__main__":
    main()