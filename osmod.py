import os
print("Current directory:",os.getcwd())
print("Files in current directory:",os.listdir())
os.mkdir("test_folder")
print("Created folder:test_folder")
os.rmdir("test_folder")
print("Removed folder:test_folder")