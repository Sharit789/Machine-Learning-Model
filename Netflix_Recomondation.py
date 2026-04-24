import pandas as pd

# Sample Netflix watch history dataset
data = {
    "Date": [
        "2026-04-01", "2026-04-01", "2026-04-02", "2026-04-02",
        "2026-04-03", "2026-04-03", "2026-04-03", "2026-04-04"
    ],
    "Show": [
        "Stranger Things", "Stranger Things", "Breaking Bad", "Breaking Bad",
        "The Witcher", "The Witcher", "The Witcher", "Friends"
    ],
    "Episode": [1, 2, 1, 2, 1, 2, 3, 1],
    "Duration_Minutes": [50, 55, 47, 50, 60, 58, 62, 25]
}

# Create DataFrame
df = pd.DataFrame(data)

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

print("Netflix Watch History:\n", df)
