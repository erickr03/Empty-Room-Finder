# NJIT Empty Room Finder

> **Status: Alpha (`v0.1.0-alpha`)**  
> This is an early command-line prototype. It currently uses manually scraped course schedule data for the active semester and requires 24-hour time inputs (`HH:MM`).
>

## Overview
The Empty Room Finder helps NJIT students find unoccupied classrooms at NJIT to study in. Based off real NJIT course schedule data, users can input a day and timeand the program outputs a list of unoccupied rooms.

## How It Works (Current Pipeline)
1. **`web_scraper/`**: Scrapes raw course schedule data from NJIT.
2. **`clean_csv.py` & `generate_csvs.py`**: Cleans and formats the raw schedule data into usable CSVs.
3. **`main.py` (`search.py` & `print_rooms.py`)**: Prompts for a day and time, checks room availability, and prints open rooms to the terminal.

## Installation & Usage
1. Clone the repository and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. *(Optional — only needed if running the web scraper)* Install Playwright browsers:
   ```bash
   playwright install
   ```
3. Run the room finder:
   ```bash
   python main.py
   ```
3. Enter a day of the week and a time in **24-hour format** (e.g., `14:30`).

### Further improvements are needed including:
 -  Add support for 12 hour format
 -  Update semester automatically
 - Automatically generate cleaned csv files if not downloaded
 - Scrape/download csv files automatically from NJIT course schedule site if files are missing
