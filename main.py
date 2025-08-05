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
                python_files.append(os.path.join(root, file))
    return python_files

# Example usage:
# Replace 'your_directory_path' with the actual path you want to search
target_directory = r'''C:\Users\User\AppData\Local\GeometryDash\geode\mods\elohmrow.death_tracker\levels''' 
found_python_files = get_python_files(target_directory)

for file_path in found_python_files:
    print(file_path)



import gd

async def get_level_name_by_id(level_id):
    """
    Retrieves the name of a Geometry Dash level given its ID.

    Args:
        level_id (int): The ID of the Geometry Dash level.

    Returns:
        str: The name of the level, or None if the level is not found.
    """
    client = gd.Client()
    try:
        level = await client.get_level(level_id)
        return level.name
    except gd.MissingAccess as e:
        print(f"Error: {e}. The level might be unlisted or private.")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None

# Example usage:
# Replace 12345678 with the actual level ID you want to query.
# Note: This needs to be run in an async context.
import asyncio

async def main():
    level_id = 12345678  # Example level ID
    level_name = await get_level_name_by_id(level_id)
    if level_name:
        print(f"The name of level ID {level_id} is: {level_name}")
    else:
        print(f"Could not retrieve the name for level ID {level_id}.")

if __name__ == "__main__":
    asyncio.run(main())