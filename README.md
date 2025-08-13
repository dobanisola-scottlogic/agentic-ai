# agentic-ai

An AI project focused on agentic systems and tools.

## Word Counter Tool

A Python script that analyzes text input and counts word frequencies, displaying results sorted by most frequent words.

### Features

- **Text Processing**: Cleans input text by removing punctuation and converting to lowercase
- **Word Counting**: Accurately counts frequency of each word
- **Sorted Results**: Displays words sorted by frequency (most frequent first)
- **Statistics**: Shows total unique words and total word count
- **Interactive**: Command-line interface for easy text input

### Usage

#### Interactive Mode

Run the script and enter your text when prompted:

```bash
python3 word_counter.py
```

#### Piped Input

You can also pipe text directly to the script:

```bash
echo "your text here" | python3 word_counter.py
```

#### Programmatic Usage

Import and use the functions in your own code:

```python
from word_counter import clean_and_tokenize, count_words, display_results

text = "Hello world! Hello Python programming."
words = clean_and_tokenize(text)
word_counts = count_words(words)
display_results(word_counts)
```

### Example

```
$ echo "The quick brown fox jumps over the lazy dog" | python3 word_counter.py

Word Counter
==============================
Enter your text: 
Word Frequency Results (sorted by most frequent):
--------------------------------------------------
the                  :   2
quick                :   1
brown                :   1
fox                  :   1
jumps                :   1
over                 :   1
lazy                 :   1
dog                  :   1
--------------------------------------------------
Total unique words: 8
Total words: 9
```

### Files

- `word_counter.py` - Main word counting script
- `example_usage.py` - Example usage demonstrations