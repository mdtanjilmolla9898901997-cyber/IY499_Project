INTERNATIONAL FOOTBALL RESULTS

GitHub Repository URL:

The code for my project is available on GitHub: https://github.com/mdtanjilmolla9898901997-cyber/IY499_Project

Identification:

Name: Md Tanjil Molla 
P-number: P534185
Course code: IY499

Declaration of Own Work:

I confirm that this assignment is my own work. Any websites or sources I used are listed at the end of this document.

Introduction:

For this project, I created an International Football Results application using Python and Tkinter.

The application allows users to view football match results from a CSV file. Users can also choose a team to see only the matches involving that team.

The main features are:

Display football match results.
Filter matches by selecting a team.
Show all matches using the "All Teams" option.
Display the newest matches first.
Show how many matches are displayed.

Installation:

To use my application:

1.Install Python 3.
2.Download the project from GitHub.
3.Make sure the results.csv file is in the same folder as the Python code.
No extra libraries are needed because I used libraries that come with Python.

How to Run the App:

1.Open the project folder.
2.Open the terminal.
3.Run this command:

python main.py

4.The application window will open.
5.Use the dropdown menu to select a team.
6.Choose "All Teams" to see every match.

App Elements:

Main Window: The window where the application is displayed.
Team Label: Shows the word "Team".
Dropdown Menu: Allows users to select a football team.
Results Table: Shows the football match results.
Date: Shows when the match was played.
Home Team & Score: Shows the home team and its score.
Away Team & Score: Shows the away team and its score.
City, Country: Shows where the match was played.
Scrollbar: Allows users to scroll through the matches.
Status Label: Shows the number of matches displayed.

Libraries Used:

Tkinter: Used to create the application window.
ttk: Used to create the dropdown menu, table and scrollbar.
CSV: Used to read match information from the CSV file.
OS: Used to find the location of the CSV file.

Project Structure:

ProjectFolder/ 
main.py - Main Python code 
results.csv - Football match results 
README.md - Project information

The main.py file contains my Python code. The results.csv file stores the football match information.

Testing:

Valid Cases:
Open the application and check that it works.
Select a team and check that its matches appear.
Select "All Teams" and check that all matches appear.
Check that the scores and dates are correct.
Check that the newest matches appear first.

Invalid Cases:
Remove the CSV file and check if the program shows an error message.
Use an empty CSV file and check what happens.
Change the CSV column names and check if the program still works.
Remove some information from a match and check the result.

Edge Cases:
Test the application with only one match.
Test the application with no matches.
Test with a large number of matches.
Check if the scrollbar works.
Check if multiple matches with the same date are displayed.

References:

Python: https://docs.python.org/3/
Tkinter: https://docs.python.org/3/library/tkinter.html
CSV: https://docs.python.org/3/library/csv.html
OS: https://docs.python.org/3/library/os.html
