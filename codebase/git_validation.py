from dotenv import set_key
import os
from pathlib import Path
from codebase.user_interaction import get_user_input


# 1. Check if the repo contains the .git folder (valid). Returns true or false
def check_git_repo(file_path):
    '''
    file_path (str): must contain the full filepath to the git repository e.g. "C:/Path/To/Repo"
    Checks if the .git folder exists in the provided path and returns True if it does, False if it doesn't.
    '''
    # Check if .git folder exists
    if(os.path.isdir(f"{file_path}/.git")):
        # .git folder exists, add to .env file
        return True
    else:
        return False
    

def search_for_git_repo(file_path):
    # search through subfolders, and then run check_git_repo on each until found. If not found, quit and prompt retry
    valid_repos = []

    print(f"Searching '{file_path}'...")
    for folder in os.listdir(file_path): # change to recursive search?
        potential_repo = os.path.join(file_path, folder)
        if check_git_repo(potential_repo):
            valid_repos.append(potential_repo)
        else:
            pass

    return valid_repos
    
def search_values_manager(list_of_dirs):
    repos_count = len(list_of_dirs)

    if repos_count == 0:
        print("No repos found.")
        return False
    else:
        if repos_count == 1:
            print(f"Found one repo. GIT_REPO will be set to:\n1. '{list_of_dirs[0]}'")
            return list_of_dirs[0]
        else:
            print("Found following repos:")
            for i in range(0,repos_count):
                print(f"{i+1}. '{list_of_dirs[i]}'")
            user_input = get_user_input(f"\nEnter number (1->{repos_count}) of repo you want to use:")

            while True:
                if not(user_input.isdigit()):
                    user_input = get_user_input(f"Not a valid number.\nEnter number (1->{repos_count}) of repo you want to use:")
                else:
                    user_input = int(user_input)
                    if 1 <= user_input <= repos_count:
                        # valid number entered ✅
                        return list_of_dirs[user_input-1]
                    else:
                        user_input = get_user_input(f"Number out of range.\nEnter number (1->{repos_count}) of repo you want to use:")

    
def check_if_filepath(file_path):
    if os.path.isdir(file_path):
        return True
    else:
        return False