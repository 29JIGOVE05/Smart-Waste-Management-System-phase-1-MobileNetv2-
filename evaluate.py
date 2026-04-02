import os
from ai_model import classify

correct = 0
total = 0

base_path = "test image"

for category in ["bio", "non_bio", "medical"]:
    folder = os.path.join(base_path, category)
    
    for file in os.listdir(folder):
        path = os.path.join(folder, file)
        
        result = classify(path)
        predicted = result["type"]
        
        # Map folder name to label
        if category == "bio":
            actual = "Biodegradable Waste"
        elif category == "non_bio":
            actual = "Non-Biodegradable Waste"
        else:
            actual = "Medical Waste"

        print(file, "→ Predicted:", predicted, "| Actual:", actual)
        if predicted == actual:
            correct += 1
        
        total += 1

accuracy = (correct / total) * 100
print("\nTotal:", total)
print("Correct:", correct)
print("Accuracy:", round(accuracy, 2), "%")