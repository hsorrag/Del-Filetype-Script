import os
import sys
#import argparse

#add functionality to read from txt file in config folder
#try using pathlib - more modern
with open(os.path.join(os.path.dirname(__file__),"config","ext_list.txt"), "r") as f:
    list_of_formats = f.read().splitlines()

#process files to delete specific file type
#maybe update os.path with pathlib?
def process_files(path, file_type):
    for folder_path, subfolders, files in os.walk(path):
        for f in files:
            f_path = os.path.join(folder_path, f)
            if f_path.endswith(f".{file_type}"):
                os.remove(f_path)
                print(f"Removed: {f_path}")
            else:
                print(f"Ignored: {f_path}")

def process_files2(path):
    for folder_path, subfolders, files in os.walk(path):
        for f in files:
            f_path = os.path.join(folder_path, f)
            if any(f_path.endswith(f".{ext}") for ext in list_of_formats):
                os.remove(f_path)
                print(f"Removed: {f_path}")
            else:
                print(f"Ignored: {f_path}")

def main():
    #argparse exploration 
    # parser = argparse.ArgumentParser(description="A script with flexible arguments.")
        # Define arguments with names (flags)
    # parser.add_argument("-n", "--name", type=str, help="Your name")
    # parser.add_argument("-a", "--age", type=int, help="Your age")
    # parser.add_argument("-c", "--city", type=str, help="Your city")
        # Parse the arguments
    # args = parser.parse_args()
    #startup_ = input()

    #argument count check
    arg_count = len(sys.argv)
    if arg_count < 2 or arg_count > 3:
        print("Usage: del_filetype.py <path> [file_type|all]")
        sys.exit(1)
    #strip quotes from path argument
    path = sys.argv[1].strip('"')
    #valid path check
    if not os.path.isdir(path):
        print(f"Error: path does not exist or is not a directory: {path}")
        sys.exit(1)
    # 2 arguments: script name, path -> all formats
    if arg_count == 2:
        process_files2(path)
    # 3 arguments: script name, path, file type -> specific type or all
    elif arg_count == 3:
        file_type = sys.argv[2].lower()
        if file_type == 'all':
            process_files2(path)
        else:
            process_files(path, file_type)
    #loop to allow user to continue deleting files without restarting script
    while True:
        user_choice = input("Continue deleting files? y/n: ").lower()

        if user_choice == 'y':
           
            new_path = input("Enter new path: ").strip('"')
            path = new_path
            new_filetype = input("Enter new filetype (mp4/mov/mkv): ")

            if new_filetype.lower() == 'all' or new_filetype.lower() == '':
                process_files2(path)
            else:
                process_files(path, new_filetype)

            
        elif user_choice == 'n':
            sys.exit(0)   
    
if __name__ == "__main__":
    main()
    
            
        

