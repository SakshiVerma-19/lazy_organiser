import os
import shutil

# --- Configuration ---
# Define file categories and their extensions
FILE_CATEGORIES = {
    "Images": ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'],
    "Documents": ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx', '.rtf'],
    "Videos": ['.mp4', '.mov', '.avi', '.mkv', '.wmv', '.flv'],
    "Audio": ['.mp3', '.wav', '.flac', '.aac', '.ogg'],
    "Code": ['.py', '.java', '.c', '.cpp', '.html', '.css', '.js', '.json'],
    "Archives": ['.zip', '.rar', '.7z', '.tar', '.gz'],
    "Others": [], # Default folder for unlisted files
}

# The folder you want to organize (CHANGE THIS to your actual Downloads path or use 'test_folder')
TARGET_DIR = os.path.join(os.getcwd(), 'test_folder') 
# --- End Configuration ---

print(f"Starting organization for directory: {TARGET_DIR}")

# --- Helper Function for Duplicates ---
def get_unique_filename(destination_path):
    """Generates a unique filename if a file with the same name already exists."""
    
    directory, filename = os.path.split(destination_path)
    base_name, extension = os.path.splitext(filename)
    
    counter = 1
    new_filename = filename
    
    # Loop until we find a name that doesn't exist
    while os.path.exists(destination_path):
        # Create a new filename (e.g., 'report (1).pdf', 'report (2).pdf')
        new_filename = f"{base_name} ({counter}){extension}"
        destination_path = os.path.join(directory, new_filename)
        counter += 1
        
    return destination_path, new_filename


# --- Main Logic Function ---
def organize_files(directory_path):
    """Scans a directory and moves files into categorized subdirectories."""
    
    for filename in os.listdir(directory_path):
        source_path = os.path.join(directory_path, filename)

        # Skip if it's a directory, the script file, or the .kiro folder
        if os.path.isdir(source_path) or filename == os.path.basename(__file__) or filename == '.kiro':
            continue

        _, file_extension = os.path.splitext(filename)
        file_extension = file_extension.lower()

        # Determine the target folder category (The missing logic!)
        target_folder = "Others" # Default category

        for category, extensions in FILE_CATEGORIES.items():
            if file_extension in extensions:
                target_folder = category
                break
        
        # Define the initial destination path
        destination_dir = os.path.join(directory_path, target_folder)
        initial_destination_path = os.path.join(destination_dir, filename)

        # Create the target folder if it doesn't exist
        if not os.path.exists(destination_dir):
            os.makedirs(destination_dir)
            print(f"Created new directory: {target_folder}")

        # Handle Duplicates and get the final, unique path
        final_destination_path, new_name = get_unique_filename(initial_destination_path)

        #  Move the file
        try:
            shutil.move(source_path, final_destination_path)
            
            if new_name != filename:
                print(f" Moved and Renamed '{filename}' to '{target_folder}/{new_name}' (Duplicate Handled)")
            else:
                print(f"Moved '{filename}' to '{target_folder}/'")
        
        except Exception as e:
            print(f"An unexpected error occurred moving '{filename}'. Error: {e}")


if __name__ == "__main__":
    if os.path.isdir(TARGET_DIR):
        organize_files(TARGET_DIR)
        print("\nOrganization Complete!")
    else:
        print(f" Error: Directory not found at {TARGET_DIR}")