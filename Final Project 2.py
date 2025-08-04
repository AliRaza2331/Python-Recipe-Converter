import re
import tkinter as tk
from tkinter import filedialog


class RecipeConverterGUI:
  """
    Sets up the window in a grid
    1. Labels : Input file, Output file, Multiplier, Converter
    2. Buttons: two Browse buttons and a Converter button
    3. Entries: 3 entries, for input, output and multiplier string values
    4. Radio button: 3 options, To Metric, To Imperial, Multiply
  """

  def __init__(self, window):
    self.window = window
    self.window.title("Recipe Unit Converter")

    # Setting up variables for the gui input
    self.input_file = tk.StringVar()
    self.output_file = tk.StringVar()
    self.converter = tk.StringVar(value="to_metric")
    self.multiplier = tk.DoubleVar(value=2.0)

    # Different elements used to diaplay the gui
    # Using .grid to postion the elements in the window

    tk.Label(window, text="Input File:").grid(row=0, column=0)
    tk.Entry(window, textvariable=self.input_file).grid(row=0, column=1)

    # This button will perform the browse_input_file function and browse files
    tk.Button(window, text="Browse",
              command=self.browse_input_file).grid(row=0, column=3)

    tk.Label(window, text="Output File:").grid(row=1, column=0)
    tk.Entry(window, textvariable=self.output_file).grid(row=1, column=1)

    # This button will perform the browse_output_file function and browse files
    tk.Button(window, text="Browse",
              command=self.browse_output_file).grid(row=1, column=3)

    # Creating a radio button for different options, metric/imperial conversion
    # Selecting each option calls the respective function
    tk.Label(window, text="Converter:").grid(row=2, column=0)
    tk.Radiobutton(window,
                   text="To Metric",
                   variable=self.converter,
                   value="to_metric").grid(row=2, column=1)
    tk.Radiobutton(window,
                   text="To Imperial",
                   variable=self.converter,
                   value="to_imperial").grid(row=2, column=2)
    tk.Radiobutton(window,
                   text="Multiply",
                   variable=self.converter,
                   value="multiply").grid(row=2, column=3)

    tk.Label(window, text="Multiplier:").grid(row=3, column=0)
    tk.Entry(window, textvariable=self.multiplier).grid(row=3, column=1)

    # Convert Button that performs all conversion functions
    tk.Button(window, text="Convert", command=self.conversion).grid(row=4,
                                                                    column=1)

  # Function to browse for input file using filedialog commands
  def browse_input_file(self):
    """
  browses an input file from the system path and saves that path for future
  """
    file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])

    # This condition checks whether a file path was selected or not
    if file_path:
      self.input_file.set(file_path)

  # Function that browses for output file using filedialog commands
  # filedialog.askopenfilename opens a dialog box that allows the user to
  # select a file to open
  def browse_output_file(self):
    """
  browses/ saves oputput file from the system path and saves that path for future
    """
    file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                             filetypes=[("Text files", "*.txt")
                                                        ])

    # This condition checks whether a file path was selected or not
    if file_path:
      self.output_file.set(file_path)

  def conversion(self):
    """
it takes values from tkinter variables using the .get() command. 
Converts each line in a loop, step by step. 
It also utilizes the exception handling for no/empty files etc.
    """
    # Using .get() to get the current (string) value of the tkinter variable
    input_file = self.input_file.get()
    output_file = self.output_file.get()
    converter = self.converter.get()
    multiplier = self.multiplier.get()

    # Makes sure input and output files are selected/generated
    if input_file and output_file:
      try:
        # Reads the input file and re-writes the output file
        with open(input_file, 'r') as infile, open(output_file,
                                                   'w') as outfile:

          for line in infile:  # Converts each line in a loop using the converting functions
            modified_line = self.recipe_line(line.strip(), converter,
                                             multiplier)
            if modified_line:
              outfile.write(modified_line + '\n')
        tk.messagebox.showinfo("Conversion Complete",
                               "Recipe conversion completed successfully!")
      except FileNotFoundError:  # Catches empty files errors
        tk.messagebox.showerror("Error", f"File not found: {input_file}")
    else:
      tk.messagebox.showerror(
          "Error", "Please provide both input and output file paths.")

  def recipe_line(self, line, converter, multiplier=None):
    """
Uses re to find recipe instruction expressions such as, "3 fl oz milk" and calls selected functions to convert such lines of text. 
For instance, to metric will call the to metric function and perform respective functions.
    """
    match = re.match(r'(\d+(\.\d+)?)\s*([a-zA-Z]+)\s(.+)', line)
    if match:
      quantity = float(match.group(1))
      unit = match.group(3)
      ingredient = match.group(4)

      if converter == 'to_metric':
        new_quantity, new_unit = convert_to_metric(quantity, unit)
      elif converter == 'to_imperial':
        new_quantity, new_unit = convert_to_imperial(quantity, unit)
      elif converter == 'multiply':
        new_quantity = multiply_quantity(quantity, multiplier)
        new_unit = unit
      else:
        return None

      modified_line = f"{new_quantity:.2f} {new_unit} {ingredient}"
      return modified_line
    else:
      return None


def convert_to_metric(quantity, unit):
  """
    converts units
  """
  # Conversion factors for metric units
  conversion_factors = {
      'tsp': 5.91939,
      'tbsp': 17.7582,
      'fl oz': 29.5735,
      'cup': 236.588,
      'pint': 473.176,
      'quart': 946.353,
      'gallon': 3785.41,
      'oz': 28.3495,
      'lb': 453.592,
  }

  # Convert to metric units
  if unit in conversion_factors:
    return quantity * conversion_factors[unit], 'ml' if unit in [
        'tsp', 'tbsp', 'fl oz', 'cup', 'pint', 'quart', 'gallon'
    ] else 'g'
  else:
    return quantity, unit


def convert_to_imperial(quantity, unit):
  """
 converts units
  """
  # Conversion factors for imperial units
  conversion_factors = {
      'ml': 0.033814,
      'g': 0.03527396,
      'kg': 2.20462,
      'l': 1.05668821,
  }

  # Convert to imperial units
  if unit in conversion_factors:
    return quantity * conversion_factors[
        unit], 'fl oz' if unit == 'ml' else 'oz' if unit == 'g' else 'lb'
  else:
    return quantity, unit


def multiply_quantity(quantity, multiplier):
  # Multiply the quantity by the given multiplier
  return quantity * multiplier


if __name__ == "__main__":
  window = tk.Tk()
  gui = RecipeConverterGUI(window)
  window.mainloop()

