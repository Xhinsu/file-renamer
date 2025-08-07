import os
import re

dir = input()
path = 'P:\\'
source_folder = path + dir
for item in os.listdir(source_folder):
  

  name= os.path.basename(item)

  res = re.search("[[A-Za-z]{3,5}]{0,1}", name)
#activate loop, if match found
  if(bool(re.search("[[A-Za-z]{3,5}]{0,1}", name))):
    newName = res.group() + ".mp4"

    
    try:
      if  os.path.join(source_folder,item) != os.path.join(source_folder,newName):
        os.rename(os.path.join(source_folder, item),
          os.path.join(source_folder, newName)
          )
        # printing renamed files
        print(newName) 
    except:
      #ignore exceptions if the file names are same and continue with the remaining files
      print("similar file name already exist")
  else:
    print("no match found")

print("end")
