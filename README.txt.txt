Projects instructions:

1. Recipe multiplier / unit converter — A program that reads the ingredients for a cooking recipe
from a text file, with lines like "11 oz powdered bhut jolokia chilies" or "1.5 c butter"
and then, upon request, does any of these things: (1) Convert from US/imperial units (cup, ounce,
pound,...) to metric units (ml, g, ...), (2) Convert from metric to US/imperial units, (3) Multiply
the recipe quantities by a given float (e.g. double or halve).

I also incorporated this function on a gui to make it more complex and well, fun.
Note: I ran the code on replit and did not have enough time to test on command prompt, it should work on both but I can assure it works on replit. 
Important: To make sure it creates an output file select the browse path for output file with proper name (i.e. metricRec.txt)

Description:
The project uses regular expression, tkinter modules and filedialogue from tkinter. 
The first funtion displays different elements of the GUI to setup the window in a grid, elements includes:
1. Labels : Input file, Output file, Multiplier, Converter
2. Buttons: two Browse buttons and a Converter button
3. Entries: 3 entries, for input, output and multiplier string values
4. Radio button: 3 options, To Metric, To Imperial, Multiply

The code uses "filedialogue.askopenfilename" to browse for text files as input
The code uses "filedialogue.asksaveasfilename" to browse/save for output text files

"Conversion" function: One of the main functions, it takes values from tkinter variables using the .get() command. Converts each line in a loop, step by step. It also utilizes the exception handling for no/empty files etc.

"recipe_line" function: Major function that uses re to find recipe instruction expressions such as, "3 fl oz milk" and calls selected functions to convert such lines of text. For instance, to metric will call the to metric function and perform respective functions.
Capturing Groups:

Note: It uses the group to capture patterns. The pattern has four sets of parentheses, indicating four capturing groups.
(\d+(\.\d+)?): Captures a decimal number, possibly with a decimal point.
\s*: Captures optional whitespace.
([a-zA-Z]+): Captures one or more alphabetical characters (the unit).
\s: Captures a single whitespace character.
(.+): Captures the remaining part of the line (the ingredient).

If the re.match function finds a match (i.e., if the pattern is present at the beginning of the line), it returns a match object (match).
The group method of the match object is then used to access the content of each capturing group.
match.group(1) retrieves the content of the first capturing group (quantity).
match.group(3) retrieves the content of the third capturing group (unit).
match.group(4) retrieves the content of the fourth capturing group (ingredient).

"convert_to_metric" and "convert_to_imperial" functions: Both are similar functions with common factors for each unit system. If the function finds those units it converts them and return the converted quantity and unit. 

Finally, a mainloop to display the GUI.


# Example usage for the main function:

# recipe_line('recipe.txt', 'recipe_imperial.txt', 'to_imperial')
# recipe_line('recipe.txt', 'recipe_metric.txt', 'to_metric')
# recipe_line('recipe.txt', 'recipe_multiply.txt', 'multiply', 2.0)