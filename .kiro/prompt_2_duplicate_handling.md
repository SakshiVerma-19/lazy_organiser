The Task	
Prompt to Kiro: "In my Python script, I'm using shutil.move but it fails when a file already exists at the destination. How can I modify the script to check for duplicates and automatically rename the file by adding a counter, like file (1).pdf?"

The Output
The AI's response providing the get_unique_filename function and the logic for checking os.path.exists().