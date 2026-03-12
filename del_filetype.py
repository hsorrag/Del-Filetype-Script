import os
import sys
import argparse

def process_files(path, file_type):
    for folder_path, subfolders, files in os.walk(path):
        for f in files:
            f_path = os.path.join(folder_path, f)
            if f_path.endswith(f".{file_type}"):
                os.remove(f_path)
                print(f"Removed: {f_path}")
            else:
                print(f"Ignored: {f_path}")

def main():

    # parser = argparse.ArgumentParser(description="A script with flexible arguments.")
        # Define arguments with names (flags)
    # parser.add_argument("-n", "--name", type=str, help="Your name")
    # parser.add_argument("-a", "--age", type=int, help="Your age")
    # parser.add_argument("-c", "--city", type=str, help="Your city")
        # Parse the arguments
    # args = parser.parse_args()

    if len(sys.argv) <3:
        print(f"Usage: del_filetype.py <path> <file_type>")
        sys.exit(1)
    
    path = sys.argv[1].strip('"')
    file_type = sys.argv[2]    
    
    
    process_files(path, file_type)
     
    while True:
        user_choice = input("Continue deleting files? y/n: ").lower()

        if user_choice == 'y':
           
            new_path = input("Enter new path: ").strip('"')
            new_filetype = input("Enter new filetype (mp4/mov/mkv): ")
            path = new_path
            file_type = new_filetype        
            process_files(path, file_type)
            
        elif user_choice == 'n':
            sys.exit(0)   
    
if __name__ == "__main__":
    main()
    
            
        

