from groq import Generate_Response

def Run_Activity():
    print("ZERO-SHOT, ONE-SHOT & FEW-SHOT LEARNING ACTIVITY")
    
    Category = input("Enter a Category (e.g., Animals, Food, City): ").strip()
    Item = input(f"Enter a Specific {Category} to Classify: ").strip()
    
    if not Category or not Item:
        print("Please Fill in Both Field to Run the Activity.")
        return
    
    # Zero-Shot Example
    Zero_Shot = f"Is {Item} a {Category}? Answer Yes or No."
    print("\n--- ZERO-SHOT LEARNING --- ")
    print(f"Response; {Generate_Response(Zero_Shot, Temperature=0.3, max_tokens=1024)}")
    
    # One-Shot Example
    One_Shot = f"""Example:
    Category: Fruit
    Item: Apple
    Answer: Yes, Apple is a Fruit.
    
    Now you try:
    Category: {Category}
    Item: {Item}
    Answer:"""
    print("\n--- ONE-SHOT LEARNING --- ")
    print(f"Response; {Generate_Response(One_Shot, Temperature=0.3, max_tokens=1024)}")
    
    # Few-Shot Example (Kept same as your Original Prompt Format)
    Few_Shot = f"""Example 1:
Category: Fruit
Item: Apple
Answer: Yes, Apple is a Fruit.

Now you try:
Category: {Category}
Item: {Item}
Answer:"""
    print("\n--- FEW-SHOT LEARNING --- ")
    print(f"Response; {Generate_Response(Few_Shot, Temperature=0.3, max_tokens=1024)}")
    
    # Creative Task
    Creative_Prompt = f"""Write a one-sentence story about the given word.
    
Example 1: Word: Moon
Story: The Moon Winked at the Lovers as they shared their First Kiss.

Word: {Item}
Story:"""
    print("\n--- CREATIVE FEW-SHOT EXAMPLE --- ")
    print(f"Response; {Generate_Response(Creative_Prompt, Temperature=0.3, max_tokens=1024)}")
    
    # Reflection Questions
    print("\n--- REFLECTION QUESTIONS --- ")
    print("1. How did the Responses differ between zero-shot, one-shot, and few-shot learning?")
    print("2. Which Approach Gave the Most Helpful Responses?")
    print("3. How did the Examples Influence the Model's Output?")    
    
if __name__ == "__main__":
    Run_Activity()