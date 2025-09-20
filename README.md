This project is a simple Python program that converts Roman numerals into integers.
It supports both standard and subtractive Roman numeral rule
How It Works:

The program reads a Roman numeral string from the user.

It scans the string from left to right.

At each step:

If the current symbol and the next symbol form a special pair (IV, IX, XL, XC, CD, CM), their combined value is added, and both characters are skipped.

Otherwise, the single symbol’s value is added, and the program moves one step forward.

The final total is printed as the integer value.
