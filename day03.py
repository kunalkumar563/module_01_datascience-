import pandas as pd

ipl = pd.read_csv("ipl_matches.csv")

print("First 5 Rows")
print(ipl.head())

print("\nColumn Names")
print(ipl.columns)

print("\nTotal Matches")
print(len(ipl))

print("\nWinning Team Count")
print(ipl['winner'].value_counts())

print("\nTop 5 Winning Teams")
print(ipl['winner'].value_counts().head())