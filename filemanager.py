import os
import shutil as sh

#making files list
#for the purpose of sorting files in a folder chosen by the user
def fileListCreator(folderpath):
    fileList = []
    try:
        items = os.listdir(folderpath)
    except:
        print("Access denied")
        return fileList
    
    for item in items:
        fullpath = os.path.join(folderpath, item)
        if os.path.isdir(fullpath):
            fileList.extend(fileListCreator(fullpath))
        else:
            fileList.append(fullpath)
    
    return fileList

#making extension lists
def extensionListCreater(file_list):
    ext_li = []
    for file_name in file_list:
        # Get only the filename (without the path)
        just_filename = os.path.basename(file_name)
        # Use rsplit to split from the right, get the extension
        if '.' in just_filename:
            ext = '.' + just_filename.rsplit('.', 1)[1]
            if ext not in ext_li:
                ext_li.append(ext)
    return ext_li

#segregating the files from file list
def segregateFile(file_li, ext_li):
    segregated_files = {}
    for i in range(len(ext_li)):
        segregated_files[ext_li[i]] = []
        for file in file_li:
           if file.endswith(ext_li[i]):
              segregated_files[ext_li[i]].append(file)
    return segregated_files

#creating folders for the extensions and getting folder names
def folderCreator(ext_li, base_path):
    folderNames = {}
    for extension in ext_li:
        foldername = extension.replace('.', '') + 'FileFolder'
        folder_path = os.path.join(base_path, foldername)
        os.makedirs(folder_path, exist_ok=True)
        folderNames[extension] = folder_path
    return folderNames

#Copying the files and placing them in the folder names
def copyFiles(segregated_files, folder_map):
    for ext, files in segregated_files.items():
        destination_folder = folder_map[ext]

        for file_path in files:
            try:
                file_name = os.path.basename(file_path)
                destination_path = os.path.join(destination_folder, file_name)

                if not os.path.exists(destination_path):
                    sh.copy2(file_path, destination_path)

            except Exception as e:
                print(f"Failed to copy {file_path}: {e}")

# Main function to orchestrate the process
def organizeFiles(folderpath):
    file_list = fileListCreator(folderpath)
    if not file_list:
        print("No files found")
        return
    
    ext_list = extensionListCreater(file_list)
    segregated_files = segregateFile(file_list, ext_list)
    folder_map = folderCreator(ext_list, folderpath)
    copyFiles(segregated_files, folder_map)
    print("Files organized successfully!")