# Printable Chart Generator

A simple Python application that creates printable grid charts with optional random numbers.

## Features

- **Customizable Grid Size**: Create grids from 2x2 up to 20x20
- **Adjustable Cell Size**: Control the size of each cell (30-150 pixels)
- **Optional Numbers**: Choose whether to display numbers in each cell
- **Random Placement**: Randomly distribute numbers 1-(total squares) across the grid
- **Preview Function**: See the chart before saving
- **Multiple Export Formats**: Save as PNG or JPEG

## Installation

1. Install Python 3.7 or higher
2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Option 1: Full Version (requires Pillow)
1. Install Pillow:
   ```bash
   pip install Pillow
   ```
2. Run the full application:
   ```bash
   python main.py
   ```

### Option 2: Simple Version (no external dependencies)
1. Run the simple version:
   ```bash
   python chart_generator_simple.py
   ```

Both versions provide the same chart generation features, but the simple version saves as PostScript files instead of PNG/JPEG.

## Configuration Options

- **Grid Size**: 2x2 up to 20x20 (default: 10x10)
- **Cell Size**: 30-150 pixels (default: 60px)
- **Number Display**: Toggle numbers on/off
- **Random Placement**: Randomize or sequential number placement

## Usage Steps

1. Choose your version (full with Pillow or simple without dependencies)
2. Configure your chart settings
3. Preview the chart to see how it looks
4. Save the chart for printing

## Default Configuration

The default settings create a 10x10 grid with numbers 1-100 randomly placed in each square, perfect for printing and various educational or organizational uses.

## Requirements

- Python 3.7+
- tkinter (included with Python)
- Pillow (optional - for PNG/JPEG export in main.py)
- No external dependencies required for chart_generator_simple.py
