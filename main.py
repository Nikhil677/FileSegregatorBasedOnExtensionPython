import filemanager as c
import os

#get file path
folderpathy = input("Enter the folder path")

fileList = []


files = c.fileListCreator(folderpathy)

extenlist = c.extensionListCreater(files)

for i in range(len(extenlist)):