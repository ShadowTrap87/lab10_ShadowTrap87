""" 
Program Name: Word Count Analyer
Author: Kennett Aguilar-Zaldana
Purpose: Reads the selected text, counts the frequency of
every word, and prints it out in an alphabetical report.
Starter Code: None
Date: 03/29/26
"""

import string
from pathlib import Path

class WordAnalyzer:
    """Anayzes word frequencies in a plain text file

    Reads the file line by line, strips the punctuation, converts to lowercase,
    and counts how many times the word apperars. Results can be printed as an 
    alphabetically sorted report.
    """