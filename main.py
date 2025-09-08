import sys
from organizer.organizer import organize_files

def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <folder_path>")
        sys.exit(1)

    folder_path = sys.argv[1]
    organize_files(folder_path)

if __name__ == "__main__":
    main()
