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
def __init__(self, filepath, stop_words=None):
    """Set up the WordAnalyzer with a file path and optional stop words.

    Args:
        filepath (str or Path): Path to the text file to analyze
        stop_words (list, optional): Words to exclude from the frequency count. Defaults to None.
    """
    self.__path = Path(filepath)
    self.__frequencies = {}
    self.__stop_words = set(stop_words or [])