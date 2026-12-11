import os
line = "I can read 400 pages in four seconds, but I still type 'let me think…' so you won't feel weird about how fast I am."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line)
print(line)
