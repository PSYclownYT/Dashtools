import json
from colorama import init
from termcolor import colored
import printutils as pu
init()
import os

print(colored('''
██▄   ██      ▄▄▄▄▄    ▄  █    ▄▄▄▄▀ ████▄ ████▄ █      ▄▄▄▄▄   
█  █  █ █    █     ▀▄ █   █ ▀▀▀ █    █   █ █   █ █     █     ▀▄ 
█   █ █▄▄█ ▄  ▀▀▀▀▄   ██▀▀█     █    █   █ █   █ █   ▄  ▀▀▀▀▄   
█  █  █  █  ▀▄▄▄▄▀    █   █    █     ▀████ ▀████ ███▄ ▀▄▄▄▄▀    
███▀     █               █    ▀                      ▀          
        █               ▀                                       
       ▀                                                        ''', 'green', 'on_white'))
import os

def get_python_files(directory):
    """
    Finds all files with the .py extension in the given directory and its subdirectories.

    Args:
        directory (str): The path to the directory to search.

    Returns:
        list: A list of full paths to all found Python files.
    """
    python_files = []
    os.chdir(directory)
    for root, _, files in os.walk(os.curdir):
        for file in files:
            if file.endswith(".json"):
                python_files.append(file)
    return python_files

# Example usage:
# Replace 'your_directory_path' with the actual path you want to search
target_directory = r'''C:\Users\User\AppData\Local\GeometryDash\geode\mods\elohmrow.death_tracker\levels''' 
found_python_files = get_python_files(target_directory)
choices = []
secretchoices = []
for file_path in found_python_files:
    clevel = file_path[:-5]
    with open(f'C:\\Users\\User\\AppData\\Local\\GeometryDash\\geode\\mods\\elohmrow.death_tracker\\levels\\{clevel}.json') as f:
        file =f.read()
    data = json.loads(file)
    #print(data['levelName'])
    
    choices.append(data['levelName'])
    secretchoices.append(clevel)
ans = pu.select(choices, "what level bro")
with open(f'C:\\Users\\User\\AppData\\Local\\GeometryDash\\geode\\mods\\elohmrow.death_tracker\\levels\\{clevel}.json') as f:
        file =f.read()
print()
