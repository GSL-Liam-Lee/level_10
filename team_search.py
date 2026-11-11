
import pandas as pd

college_records = pd.read_csv("/Users/liam/Desktop/is303_level10/cfb.csv")

year = int(input("Enter a season to analyze: "))

selected_season = college_records[college_records["Season"] == year]

if selected_season.empty:
    print(f"Season {year} was not found.")

else:
    # Create a dictionary
    win_categories = {
        "10 or more wins": [],
        "8-9 wins": [],
        "6-7 wins": [],
        "Fewer than 6 wins": []
    }

    # Loop through each team
    for index, team in selected_season.iterrows():

        wins = team["Win"]
        team_name = team["Team"]

        # Classify teams using selection
        if wins >= 10:
            win_categories["10 or more wins"].append(team_name)

        elif wins >= 8:
            win_categories["8-9 wins"].append(team_name)

        elif wins >= 6:
            win_categories["6-7 wins"].append(team_name)

        else:
            win_categories["Fewer than 6 wins"].append(team_name)

    # Display results
    print(f"\nCollege Football Results for {year}\n")

    for category, teams in win_categories.items():
        print(category + ":")

        for team in teams:
            print(team)

        print()
