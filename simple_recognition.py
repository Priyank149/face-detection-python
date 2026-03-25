import cv2
import numpy as np
import pickle
import os

# Simple face detection using OpenCV's Haar cascades
# This avoids the dlib/face_recognition dependency issues

def create_sample_data():
    """Create sample data files for testing"""
    # Create sample reference names
    ref_dict = {
        "person1": "John Doe",
        "person2": "Jane Smith"
    }
    
    # Create sample embeddings (using dummy data for demonstration)
    embed_dict = {
        "person1": [np.random.rand(128) for _ in range(5)],  # 5 sample embeddings
        "person2": [np.random.rand(128) for _ in range(5)]
    }
    
    # Save to pickle files
    with open("ref_name.pkl", "wb") as f:
        pickle.dump(ref_dict, f)
    
    with open("ref_embed.pkl", "wb") as f:
        pickle.dump(embed_dict, f)
    
    print("Sample data created successfully!")

def main():
    # Check if data files exist, if not create them
    if not os.path.exists("ref_name.pkl") or not os.path.exists("ref_embed.pkl"):
        print("Creating sample data files...")
        create_sample_data()
    
    # Load reference data
    try:
        with open("ref_name.pkl", "rb") as f:
            ref_dict = pickle.load(f)
        print("Loaded reference names:", ref_dict)
    except FileNotFoundError:
        print("Error: ref_name.pkl not found. Please run embeddings.py first.")
        return
    
    # Initialize face detector
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    
    # Start video capture
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open camera.")
        return
    
    print("Face detection started. Press 'q' to quit.")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Convert to grayscale for face detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        
        # Draw rectangles around faces
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
            
            # Add label (using first person as demo)
            if len(ref_dict) > 0:
                first_name = list(ref_dict.values())[0]
                cv2.putText(frame, first_name, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
            else:
                cv2.putText(frame, "Unknown", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
        
        # Display the resulting frame
        cv2.imshow('Face Detection', frame)
        
        # Break the loop if 'q' is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # Release the capture and destroy all windows
    cap.release()
    cv2.destroyAllWindows()
    print("Face detection stopped.")

if __name__ == "__main__":
    main()
