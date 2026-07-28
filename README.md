# CodeChef Profile Scraper

A Python-based web scraper that extracts publicly available information from a CodeChef user profile using **Requests** and **BeautifulSoup**.

## Features

* Extracts the **username** from the profile URL.
* Retrieves the **total number of problems solved**.
* Collects available **CodeChef badges**.
* Extracts the number of problems solved by difficulty:

  * Easy
  * Medium
  * Hard
* Stores all extracted information in a Python dictionary for further processing.
* Displays the extracted data in a clean and readable format.

## Technologies Used

* Python 3.x
* Requests
* BeautifulSoup4 (bs4)
* Regular Expressions (re)

## Project Structure

```
CodeChef-Profile-Scraper/
│
├── codechef_scraper.py
├── README.md
└── requirements.txt
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/CodeChef-Profile-Scraper.git
cd CodeChef-Profile-Scraper
```

### 2. Install dependencies

```bash
pip install requests beautifulsoup4
```

or

```bash
pip install -r requirements.txt
```

## Usage

Open the Python file and replace the profile URL with any valid CodeChef profile.

```python
PROFILE_URL = "https://www.codechef.com/users/your_username"
```

Run the script:

```bash
python codechef_scraper.py
```

## Sample Output

```
Profile URL: https://www.codechef.com/users/yuvashri_25
Username: yuvashri_25
Total Problems Solved: 325

Badges:
- Problem Solver
- Star Performer

Difficulty Counts
Easy   : 180
Medium : 110
Hard   : 35
```

> **Note:** The output above is only an example and may differ depending on the user's profile.

## Extracted Data Structure

The scraper stores the extracted information in the following dictionary format:

```python
profile_data = {
    "Username": "yuvashri_25",
    "Profile_URL": "https://www.codechef.com/users/yuvashri_25",
    "Total_Solved": 325,
    "Badges": [
        "Problem Solver",
        "Star Performer"
    ],
    "Difficulty_Counts": {
        "Easy": 180,
        "Medium": 110,
        "Hard": 35
    }
}
```

## How It Works

1. Sends an HTTP request to the CodeChef profile page.
2. Parses the HTML using BeautifulSoup.
3. Extracts the username from the URL.
4. Searches the page for the **Total Problems Solved** value.
5. Collects all available badge names.
6. Parses the problems solved table to obtain counts for Easy, Medium, and Hard problems.
7. Stores the extracted information in a dictionary.
8. Prints the results to the console.

## Requirements

* Python 3.8 or later
* Internet connection
* Public CodeChef profile

## Limitations

* Works only for publicly accessible CodeChef profiles.
* Relies on the current HTML structure of the CodeChef website.
* If CodeChef changes its webpage layout, some selectors may need to be updated.
* Badge extraction depends on the profile page structure and may require adjustments if the website changes.

## Future Enhancements

* Export data to CSV, JSON, or Excel.
* Build a Streamlit web application.
* Scrape multiple profiles in a single run.
* Add rating, global rank, country rank, and contest statistics.
* Improve error handling and logging.
* Add support for asynchronous scraping.
* Create a REST API for profile data retrieval.

## Example Applications

* Student coding profile analysis
* Placement portfolio generation
* Coding profile dashboards
* Competitive programming analytics
* Academic projects on web scraping
* Developer portfolio automation

## Disclaimer

This project scrapes only publicly available information from CodeChef profiles. It is intended solely for educational and research purposes. Users should comply with CodeChef's Terms of Service and avoid excessive or automated requests that may impact the website.

## Author

**Your Name**

GitHub: https://github.com/Manojk246
