#!/usr/bin/env python3
"""
Example usage of the word counter functionality.
This demonstrates how to use the word_counter functions programmatically.
"""

from word_counter import clean_and_tokenize, count_words, display_results


def example_usage():
    """Demonstrate the word counter functionality with different examples."""
    
    examples = [
        "Hello world! Hello Python. World of programming is amazing.",
        "The quick brown fox jumps over the lazy dog",
        "Python Python Python is awesome! Programming with Python is fun.",
        "One two three. Three two one. One one two three three three."
    ]
    
    for i, text in enumerate(examples, 1):
        print(f"\nExample {i}: '{text}'")
        words = clean_and_tokenize(text)
        word_counts = count_words(words)
        display_results(word_counts)


if __name__ == "__main__":
    example_usage()
