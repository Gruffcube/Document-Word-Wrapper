from pathlib import Path
import os
import sys
from sys import exit



def get_appdata_folder(app_name:str):
    '''
    Finds the base directory. This is located inside the APPDATA folder, 
    or it's alternatives on MacOS or Linux. Can also be used to create / 
    regenerate folders inside said folder. 
    '''
    
    
    # Checks for Windows
    
    if sys.platform.startswith("win"):
        base_dir = os.getenv("APPDATA", os.path.expanduser("~\\AppData\\Roaming"))
    
        
    # Checks for MacOS
    
    elif sys.platform.startswith("darwin"):
        base_dir = os.path.expanduser("~/Library/Application Support")
    
        
    # Checks for Linux / Unix. Other operating systems fall here but are not
    # supported.
    
    else:
        base_dir = os.getenv("XDG_DATA_HOME", os.path.expanduser("~/.local/share"))
    
    
    # Processes final directory
    
    app_dir = Path(base_dir) / app_name
    app_dir.mkdir(parents=True, exist_ok=True)
    
    return app_dir



while True:
    LINE_LENGTH = input("Enter a line length: ").strip()
    
    try:
        LINE_LENGTH = int(LINE_LENGTH)
        break
    
    except:
        print("Please enter an integer.")
        continue
    
    
    if LINE_LENGTH < 1:
        print("Enter a number greater than or equal to 1.")
        continue


while True:
    TEXT_PATH = Path(input("Enter a filepath: ").strip())
    
    if not TEXT_PATH.is_file():
        print("That is not a file.")
        continue
    
    try:
        with open(TEXT_PATH, 'r') as f:
            loaded_string = f.read()
            loaded_string = loaded_string.strip()
            
        break
    
    except:
        print("Could not load text file.")
        continue


output_list = []

for i, line in enumerate(loaded_string.splitlines()):
    output_list.append(f'{i+1} {(3 - len(str(i+1))) * " "} |   {line.rstrip()}')
    
i = 0
while True:
    if len(output_list) <= i+1:
        break 
    
    if LINE_LENGTH < len(output_list[i]):
        output_list.insert(i+1, f' ⮑ {output_list[i][LINE_LENGTH:]}')
        
        output_list[i] = output_list[i][:LINE_LENGTH]
    
    if i >= 1000000:
        print("FAILED - Line length may be too short")
        exit()
    
    i += 1

output_string = '\n'.join(output_list)
output_string += '\n'

output_path = get_appdata_folder('line_number_appender')
output_path = Path(output_path, f'{TEXT_PATH.name} - enumerated')

with open(output_path, 'w') as f:
    f.write(output_string)

print(f"Enumerated code as {output_path}")
