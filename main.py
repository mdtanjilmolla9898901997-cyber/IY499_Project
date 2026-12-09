import tkinter as tk
from tkinter import ttk
import csv
import os


folder = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(folder, "results.csv")
def load_matches():
    matches = []

    try:
        with open(FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                matches.append(row)
    except FileNotFoundError:
        print("Could not find results.csv")
        return []

    matches.sort(key=get_date, reverse=True)
    return matches

def get_date(match):
    return match["date"]


def load_matches():
  
    matches = []
    with open(FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            matches.append(row)

   
    matches.sort(key=get_date, reverse=True)
    return matches


def get_teams(matches):
  
    teams = []
    for match in matches:
        if match["home_team"] not in teams:
            teams.append(match["home_team"])
        if match["away_team"] not in teams:
            teams.append(match["away_team"])

    teams.sort()
    return teams


def show_matches(event=None):
    team = team_menu.get()


    for row in table.get_children():
        table.delete(row)

 
    count = 0
    for match in all_matches:
        home = match["home_team"]
        away = match["away_team"]

        if team == "All Teams" or team == home or team == away:
            date = match["date"]
            home_text = home + "  " + match["home_score"]
            away_text = away + "  " + match["away_score"]
            place = match["city"] + ", " + match["country"]

            table.insert("", tk.END, values=(date, home_text, away_text, place))
            count = count + 1

    status.config(text=str(count) + " matches - " + team)



all_matches = load_matches()

window = tk.Tk()
window.title("International Football Results")
window.geometry("1000x600")

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Treeview.Heading",
    background="yellow",
    foreground="black"
)


top = tk.Frame(window)
top.pack(fill="x", padx=10, pady=10)

tk.Label(top, text="Team:").pack(side="left")

team_choices = ["All Teams"] + get_teams(all_matches)
team_menu = ttk.Combobox(top, values=team_choices, state="readonly", width=30)
team_menu.set("All Teams")
team_menu.pack(side="left", padx=5)

team_menu.bind("ComboboxSelected", show_matches)

middle = tk.Frame(window)
middle.pack(fill="both", expand=True, padx=10)

columns = ("date", "home", "away", "place")
table = ttk.Treeview(middle, columns=columns, show="headings")

table.heading("date", text="Date")
table.heading("home", text="Home Team & Score")
table.heading("away", text="Away Team & Score")
table.heading("place", text="City, Country")

table.column("date", width=90, anchor="center")
table.column("home", width=220)
table.column("away", width=220)
table.column("place", width=280)


scroll = ttk.Scrollbar(middle, orient="vertical", command=table.yview)
table.configure(yscrollcommand=scroll.set)

table.pack(side="left", fill="both", expand=True)
scroll.pack(side="right", fill="y")

status = tk.Label(window, text="", anchor="w")
status.pack(fill="x", padx=10, pady=5)


show_matches()     
window.mainloop()  