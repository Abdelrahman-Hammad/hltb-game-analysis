Video Game Playtime Analysis

How long does it take to beat a video game? This project cleans and analyzes a HowLongToBeat dataset using Pandas and NumPy.

Dataset

The data is in data/all-games.csv and comes from hltb-scraper. It has 35,922 rows and 16 columns. After cleaning there are 17,280 rows and 14 columns.

How to Run

Install the libraries:

bash
pip install pandas numpy

Then run the script from the project folder:

bash
py analysis.py
Data Cleaning
Converted the four playtime columns to numbers. Invalid values became NaN
Dropped Co-Op and Vs. because more than 99% of their values were missing
Removed games with no title or no main story time
Filled missing Type values with Base Game and missing text values with Unknown
Filled the other missing playtimes with the median because the data has large outliers
Results
The average main story takes 8.21 hours with a standard deviation of about 12.35
1,669 games take more than 20 hours to finish and 15,611 take 20 hours or less
Base games average 8.42 hours (median 4.5) while DLCs and expansions average 3.70 hours (median 2)
869 games need more than 20 hours for the main story and more than 50 hours for full completion
The longest main story is Anti-Idle: The Game at 420 hours
Limitations

Some playtimes are estimates because missing values were filled with the median. This can affect the difference between completionist and main story time and may even make it negative. Idle and endless games also pull the average up.

What I Practiced
Cleaning messy data and handling missing values
Selecting, filtering, sorting and grouping data with Pandas
Calculating statistics, labeling values and normalizing data with NumPy
Organizing code into functions
Using Git branches and publishing the project on GitHub
## Author
Abdelrahman Hammad

## Results
The grouped summary table in results/summary.csv compares game count, mean, and median Main Story hours across game types, showing Base Games average 8.42 hours while DLC/Expansion entries average 3.70 hours. The Main_Story_Zscore column standardizes playtime relative to the mean (8.21 hours) and standard deviation (12.35 hours), making it easy to spot unusually long or short games.

## Project Notes
Additional charts and summary exports are stored inside the results folder.
