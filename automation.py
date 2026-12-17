import os
import shutil

# Create sample folder and files for testing
os.makedirs("sample_files", exist_ok=True)
for name in ["photo1.jpg", "photo2.png", "notes.txt", "report.txt"]:
    open(os.path.join("sample_files", name), "w").close()

print("Before organizing:", os.listdir("sample_files"))

# Create folders
os.makedirs("sample_files/Images", exist_ok=True)
os.makedirs("sample_files/Documents", exist_ok=True)

# Move files automatically
for file in os.listdir("sample_files"):
    path = os.path.join("sample_files", file)
    if file.endswith((".jpg", ".png")):
        shutil.move(path, "sample_files/Images")
        print(f"Moved {file} -> Images")
    elif file.endswith(".txt"):
        shutil.move(path, "sample_files/Documents")
        print(f"Moved {file} -> Documents")

print("\nAutomation completed successfully!")
print("Images:", os.listdir("sample_files/Images"))
print("Documents:", os.listdir("sample_files/Documents"))