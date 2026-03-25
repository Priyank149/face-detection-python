import cv2
import numpy as np
import pickle
import os

def create_sample_embeddings():
    """Create sample embeddings for demonstration"""
    
    # Get user input
    name = input("Enter name: ")
    ref_id = input("Enter ID: ")
    
    # Load existing reference names if they exist
    try:
        with open("ref_name.pkl", "rb") as f:
            ref_dict = pickle.load(f)
    except (FileNotFoundError, EOFError):
        ref_dict = {}
    
    # Add new person
    ref_dict[ref_id] = name
    
    # Save reference names
    with open("ref_name.pkl", "wb") as f:
        pickle.dump(ref_dict, f)
    
    # Load existing embeddings if they exist
    try:
        with open("ref_embed.pkl", "rb") as f:
            embed_dict = pickle.load(f)
    except (FileNotFoundError, EOFError):
        embed_dict = {}
    
    # Create dummy embeddings (128-dimensional vectors)
    # In a real application, these would be actual face embeddings
    embeddings = [np.random.rand(128) for _ in range(5)]
    
    # Add embeddings for this person
    if ref_id in embed_dict:
        embed_dict[ref_id].extend(embeddings)
    else:
        embed_dict[ref_id] = embeddings
    
    # Save embeddings
    with open("ref_embed.pkl", "wb") as f:
        pickle.dump(embed_dict, f)
    
    print(f"Successfully created embeddings for {name} (ID: {ref_id})")
    print(f"Total people in database: {len(ref_dict)}")
    
    # Show current database
    print("\nCurrent database:")
    for pid, pname in ref_dict.items():
        embed_count = len(embed_dict.get(pid, []))
        print(f"  {pname} (ID: {pid}) - {embed_count} embeddings")

def main():
    print("Face Embedding Creator (Simplified)")
    print("====================================")
    print("This creates dummy embeddings for demonstration purposes.")
    print("In a real application, these would be actual face embeddings.")
    print()
    
    create_sample_embeddings()

if __name__ == "__main__":
    main()
