#!/usr/bin/env python3
"""
Word Counter Script

This script takes a string of text as input and counts how many times each word appears.
It prints the results sorted by the most frequent word first.
"""

import re
from collections import Counter
from typing import Dict, List, Tuple


def clean_and_tokenize(text: str) -> List[str]:
    """
    Clean the input text and tokenize it into words.
    
    Args:
        text: Input text string
        
    Returns:
        List of cleaned words in lowercase
    """
    # Convert to lowercase and remove punctuation, keep only alphanumeric characters and spaces
    cleaned_text = re.sub(r'[^\w\s]', '', text.lower())
    # Split into words and filter out empty strings
    words = [word for word in cleaned_text.split() if word.strip()]
    return words


def count_words(words: List[str]) -> Counter:
    """
    Count the frequency of each word.
    
    Args:
        words: List of words to count
        
    Returns:
        Counter object with word frequencies
    """
    return Counter(words)


def display_results(word_counts: Counter) -> None:
    """
    Display the word count results sorted by frequency (most frequent first).
    
    Args:
        word_counts: Counter object with word frequencies
    """
    if not word_counts:
        print("No words found in the input text.")
        return
    
    print("\nWord Frequency Results (sorted by most frequent):")
    print("-" * 50)
    
    # Sort by count (descending), then alphabetically for ties
    sorted_words = word_counts.most_common()
    
    for word, count in sorted_words:
        print(f"{word:<20} : {count:>3}")
    
    print("-" * 50)
    print(f"Total unique words: {len(word_counts)}")
    print(f"Total words: {sum(word_counts.values())}")


def main():
    """
    Main function to run the word counter application.
    """
    print("Word Counter")
    print("=" * 30)
    
    # Get input from user
    text_input = input("Enter your text: ").strip()
    
    if not text_input:
        print("No text provided. Exiting.")
        return
    
    # Process the text
    words = clean_and_tokenize(text_input)
    
    if not words:
        print("No valid words found in the input text.")
        return
    
    # Count words
    word_counts = count_words(words)
    
    # Display results
    display_results(word_counts)


if __name__ == "__main__":
    main()
