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
            stop_words (list, optional): Words to exclude from the frequency count. 
            Defaults to None.
        """
        self.__path = Path(filepath)
        self.__frequencies = {}
        self.__stop_words = set(stop_words or [])
    def process_file(self):
        """Reads and analyzes the text file, building the word frequency dictionary.

        Returns:
            bool: True if the file was read and processed successfully,
            False if the file was not found or a FileNotFoundError occurred.
        """
        if not self.__path.exists():
            print(f"\n [Error] File not found: {self.__path}")
            return False
        
        translator = str.maketrans("", "", string.punctuation)
        fh = None

        try:
            fh = self.__path.open(encoding="utf-8")
            # Read one line at a time - memory efficient for large files
            for line in fh:
                # Remove all punctuation, then convert entire line to lowercase
                clean = line.translate(translator).lower()

                # Split the cleaned line into individual words on whitespace
                for word in clean.split():
                    # Skip empty strings and any stop words
                    if word and word not in self.__stop_words:
                        # Count the word: get current count (default 0), add 1
                        self.__frequencies[word] = self.__frequencies.get(word, 0) + 1

            return True # Signal to the caller that processing succeeded
        
        except FileNotFoundError:
            # Handles a race condition: file existed at .exists() check but was
            #deleted before .open() could run
            print(f"\n [Error] File disappeared during reading: {self.__path}")
            return False
        
        finally:
            # Always executes
            # Gurantees the file handle is closed and system resources are freed.
            if fh:
                fh.close()

    def print_report(self):
        """Print each word and its frequency count in alphabetical order.
        """
        if not self.__frequencies:
            print("\n (No words found in file.)")
            return
            
        sorted_words = sorted(self.__frequencies.keys())

        for word in sorted_words:
            print(f" {word:<15} :: {self.__frequencies[word]}")
    def main():
        """Display the files selection menu, get the user's choice, and run the
        WordAnalyzer on the selected file. Loops until the user exits
        """
        files = {
            "1": Path ("monte_cristo.txt"),
            "2": Path ("princess_mars.txt"),
            "3": Path ("Tarzen.txt"),
            "4": Path ("treasure_island.txt"),
        }

        labels = {
            "1": "The Count of Monte Cristo",
            "2": "A Princess of Mars",
            "3": "Tarzan of the Apes",
            "4": "Treasure Island",
        }

        EXIT_KEY = "5"

        while True:
            print("\n--- Word Analyzer ---")
            print("Please select a file to analzye:")
            for key in files:
                print(f" {key}, {labels[key]}")
            print(f" {EXIT_KEY}. Exit")

            choice = input("\n Enter your choice (1-5): ").strip()

            if choice == EXIT_KEY:
                print("\nGoodbye!")
                break

            if choice not in files:
                print(f"\n Invalid choice. Please select from 1-{EXIT_KEY},")
                input("\nPress Enter to return to the menu...")
                continue

            selected_path = files[choice]
            print(f"\nProcessing '{selected_path.name}'...\n")

            analyzer = WordAnalyzer(selected_path)
            success = analyzer.process_file()

            if success:
                analyzer.print_report()
            
            input("\nPress Enter to return to the menu...")

if __name__ == "__main__":
    main()