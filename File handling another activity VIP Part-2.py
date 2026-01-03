import os
print("checking If codingal.txt exists or not.... ")
if os.path.exists("codingal.txt"):
    os.remove("Codingal.txt")
else:
    print("This file does not exist")