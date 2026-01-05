import filemanager as fm
import os

def display_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("FILE SEGREGATION TOOL")
    print("="*50)
    print("1. Organize files by extension")
    print("2. View file list and extensions")
    print("3. Exit")
    print("="*50)

def view_files_and_extensions():
    """View files and their extensions without organizing"""
    folder_path = input("\nEnter the folder path: ").strip()
    
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' does not exist.")
        return
    
    try:
        file_list = fm.fileListCreator(folder_path)
        
        if not file_list:
            print("No files found in the folder.")
            return
        
        print(f"\nFound {len(file_list)} file(s):")
        print("-" * 50)
        for file in file_list:
            print(f"  {file}")
        
        ext_list = fm.extensionListCreater(file_list)
        print(f"\nExtensions found: {ext_list}")
        
        segregated = fm.segregateFile(file_list, ext_list)
        print("\nFiles by extension:")
        print("-" * 50)
        for ext, files in segregated.items():
            print(f"{ext}: {len(files)} file(s)")
            
    except Exception as e:
        print(f"Error: {e}")

def organize_files():
    """Organize files by extension"""
    folder_path = input("\nEnter the folder path to organize: ").strip()
    
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' does not exist.")
        return
    
    confirm = input(f"\nAre you sure you want to organize files in '{folder_path}'? (yes/no): ").strip().lower()
    
    if confirm == 'yes':
        try:
            fm.organizeFiles(folder_path)
        except Exception as e:
            print(f"Error during organization: {e}")
    else:
        print("Operation cancelled.")

def main():
    """Main function to run the file segregation tool"""
    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            organize_files()
        elif choice == '2':
            view_files_and_extensions()
        elif choice == '3':
            print("Thank you for using File Segregation Tool. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()