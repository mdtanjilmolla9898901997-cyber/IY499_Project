import tkinter as tk
import csv


def save():
    with open("matches.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            team1.get(),
            team2.get(),
            score1.get(),
            score2.get()
        ])

    print("match saved")

def show():
    box.delete(0, tk.END)

    try: 

        with open("matches.csv", "r", newline="") as file:
            for row in csv.reader(file):   reader = csv.reader(file)
            box.insert(
                tk.END,
                f"{row[0]} {row[2]} - {row[3]} {row[1]}"
            )
    except FileNotFoundEror:
        box.insert(tk.END, "No matches saved yet")
root = tk.Tk()
root.title("Football Match Tracker")

tk.Label(root, text="Home Team").pack()
team1 = tk.Entry(root)
team1.pack()

tk.Label(root, text="Away Team").pack()
team2 = tk.Entry(root)
team2.pack()
tk.Label(root, text="Home Score").pack()
score1 = tk.Entry(root)
score1.pack()

tk.Label(root, text="Away Score").pack()
score2 = tk.Entry(root)
score2.pack()

tk.Button(root, text="Save Match", command=save).pack()
tk.Button(root, text="View Matches", command=show).pack()


box = tk.Listbox(root, width=40)
box.pack()

root.mainloop()