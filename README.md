# BookBot 📚

[![Python](https://img.shields.io/badge/Language-Python-blue.svg)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Complete-brightgreen.svg)]()
[![License](https://img.shields.io/badge/License-Unspecified-lightgrey.svg)](#license)

BookBot is a simple, **Python-based command-line tool** designed to perform basic analysis on text files (such as digital books or documents). It efficiently reads a text file, calculates the **total word count**, and generates a **frequency report** for every character found in the text.

***

## ✨ Features

* **Word Counting:** Accurately determines the total number of words in the provided text file.
* **Character Frequency Analysis:** Generates a detailed report of how many times each character (a-z) appears in the document.
* **Case-Insensitive Counting:** Analysis is performed without case sensitivity for a more accurate alphabetical frequency report.
* **Simple Command-Line Interface:** Easy to run with a single command and file path.

***

## 🚀 Getting Started

These instructions will get you a copy of the project up and running on your local machine.

### Prerequisites

You need **Python 3.x** installed on your system.

### Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/MirisanCatalin/bookbot.git](https://github.com/MirisanCatalin/bookbot.git)
    cd bookbot
    ```

2.  **Add your text file:**
    Place the text file you wish to analyze (e.g., `frankenstein.txt`) in the root directory or specify its path when running the script.

### Usage

Run the `main.py` script and pass the path to your desired text file as the first argument:

```bash
python main.py path/to/your/book.txt
