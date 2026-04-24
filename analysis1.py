import pandas as pd
import sys

def interactive_consultant():
    # 1. Load and Clean Data
    df = pd.read_csv("data/injection_molding_qa.csv")
    df = df.dropna(subset=['Answers']) # Remove the 2 rows with empty answers
    
    print("--- 🧠 Injection Molding Expert System Active ---")
    print("Type a defect (e.g., 'warping') or 'quit' to exit.")

    while True:
        user_input = input("\nWhat issue are you seeing? > ").lower()
        
        if user_input == 'quit':
            break
            
        # 2. Search the Questions column for the user's keyword
        results = df[df['Questions'].str.contains(user_input, case=False, na=False)]
        
        if not results.empty:
            print(f"\nFound {len(results)} relevant solution(s):")
            print("-" * 30)
            # Show the first match found
            print(f"Match Found: {results.iloc[0]['Questions']}")
            print(f"\nExpert Advice:\n{results.iloc[0]['Answers']}")
        else:
            print(f"❌ No specific advice found for '{user_input}'. Try keywords like 'temp', 'pressure', or 'sink'.")

if __name__ == "__main__":
    interactive_consultant()