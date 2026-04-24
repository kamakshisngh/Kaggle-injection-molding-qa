import pandas as pd

def analyze_molding_qa():
    # Load the data (Using your specific column names)
    df = pd.read_csv("data/injection_molding_qa.csv")
    
    # 1. Basic Stats
    print(f"Total entries: {len(df)}")
    
    # 2. Define Technical Keywords to find "Meaning"
    topics = {
        "Defects": ["sink mark", "warpage", "flash", "burn", "short shot"],
        "Settings": ["temperature", "pressure", "speed", "cycle time"],
        "Materials": ["polymer", "resin", "polypropylene", "nylon", "abs"],
        "Maintenance": ["mold cleaning", "lubrication", "hydraulic"]
    }

    print("\n--- Topic Distribution in Questions ---")
    
    # Create a simple summary
    for topic, keywords in topics.items():
        # Count how many questions mention any of the keywords
        mask = df['Questions'].str.contains('|'.join(keywords), case=False, na=False)
        count = mask.sum()
        print(f"{topic}: {count} questions")

    # 3. Quick Search: Show me a random troubleshooting tip
    print("\n--- Sample Troubleshooting Tip ---")
    defect_qa = df[df['Questions'].str.contains("sink mark", case=False, na=False)].iloc[0]
    print(f"Q: {defect_qa['Questions']}")
    print(f"A: {defect_qa['Answers']}")

if __name__ == "__main__":
    analyze_molding_qa()