from dotenv import load_dotenv, set_key
import os
from pathlib import Path
import codebase.git_validation as git_validation
import codebase.user_interaction as user_interaction

'''
This will check the .env file for the GIT_REPO variable, and validate it

Build class with following structure:

Attributes:
- env_file (str): the path to the .env file
- git_repo (str): the path to the git repository

Methods:
- get() for env_file
- get() for git_repo
- check env file exists
- create env file
- read env file contents
- write git_repo to env_file
'''

class env_manager:
    
    def __init__(self):
        '''
        self.env_file should be current file_path + "/Config/.env"
        self.git_repo should be blank string until validated
        '''
        self.env_file = Path(__file__).resolve().parent / "Config/.env" # file_path to env_file including .env
        self.git_repo = "" # eventual file_path to the git repository

        self.config() # auto run configuration when instance is created

    def get_env_file(self):
        # 1. get() for env_file
        '''
        Parameters: Self
        Does: Returns value in self.env_file
        Returns: self.env_file(str)
        '''
        return self.env_file

    def get_git_repo(self):
        # 2. get() for git_repo
        '''
        Parameters: Self
        Does: Returns value in self.git_repo
        Returns: self.git_repo(str)
        '''
        return self.git_repo
    
    def check_config_folder_exists(self):
        try:
            config_dir = self.env_file.parent  # Gets the "Config" folder
            config_dir.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            print(f"Error creating config folder: {e}")

    def check_env_exists(self):
        # 3. check env file exists
        '''
        Parameters: self
        Does: Checks if there is an env file at self.env_file.
        Returns: True if yes, False if no
        '''
        if self.env_file.exists():
            return True
        else:
            return False
        
    def create_env_file(self):
        # 4. create env file
        '''
        Parameters: self (specifically self.env_file)
        Does: Creates an env file at self.env_file
        Returns: Nothing
        '''
        self.check_config_folder_exists()

        try:
            with open(self.env_file, 'w') as fp:
                pass
        except Exception as e:
            print(f"Unknown error occurred while creating .env file: {e}\n Quitting program.")
            quit()

    def check_env_file_contents(self):
        # 5. read env file contents
        '''
        Parameters: self (specifically self.env_file)
        Does: Opens env file, checks if GIT_REPO variable exists. Creates variable if it doesn't exist
        Returns:
        '''
        if load_dotenv(self.env_file, override=True) == False:
            return False
        else:
            print(f"GIT_REPO variable found in .env file:\n{os.environ.get('GIT_REPO')}\n")
            self.git_repo = os.environ.get('GIT_REPO')
            return True

    def write_git_repo_to_env(self, empty=True):
        # 6. write git_repo to env_file
        '''
        Parameters: self
        Does: puts the value of self.git_repo into the env file at self.env_file
        Returns: Nothing
        '''
        if empty == True:
            try:
                with open(self.env_file, 'w') as fp:
                    fp.write(f"GIT_REPO={self.git_repo}")
            except Exception as e:
                print(f"Unknown error occurred while writing to .env file: {e}\n Quitting program.")
                quit()
        elif empty == False:
            try:
                set_key(self.env_file, "GIT_REPO", self.git_repo)
            except Exception as e:
                print(f"Unknown error occurred while writing to .env file: {e}\n Quitting program.")
                quit()
        else:
            print("Invalid value for 'empty' parameter when calling write_git_repo_to_env().\n" \
                  "Value must be True or False. Quitting program.")
            quit()

    def set_git_repo(self, file_path):
        '''
        Parameters: self, file_path (str)
        Does: sets self.git_repo to the value of file_path
        Returns: Nothing
        '''
        self.git_repo = file_path

    def config(self):
        '''
        This will run the configuration process, calling all methods (like main() would)
        1. Check env exists: check_env_exists()
            a. If it doesn't exist, create env file
                i. Move to next step
            b. If it does exist, move to next step
        2. Check env file contents: check_env_file_contents()
            a. If GIT_REPO variable doesn't exist, prompt user to enter path, 
                i. Set user entered repo path to self.git_repo
            b. If GIT_REPO variable does exist, load into self.git_repo
        3. Check if self.git_repo is a valid file_path: check_if_file_path()
            a. If it is a file_path, move to next step
            b. If it isn't a file_path, prompt user to enter a valid file_path
                i. Set user entered repo path to self.git_repo
        4. Check if self.git_repo is a valid git repository
            a. If it is, write git repo file_path to the env file
                i. Config done!
            b. If it isn't, prompt user to enter a valid git repository file_path
                i. Set user entered repo path to self.git_repo
                ii. Write to env file
        '''
        # 1.
        if self.check_env_exists() == False:
            print(".env file not found, creating file now...")
            self.create_env_file()
            print(f"Created .env file at '{self.env_file}'.")
        else:
            pass

        # 2.
        if self.check_env_file_contents() == False:
            git_repo = user_interaction.get_user_input("No GIT_REPO value found.\nEnter the full filepath to your git repository:\n")
            self.set_git_repo(git_repo)
        else:
            self.set_git_repo(os.environ.get('GIT_REPO'))

        while True:
            # 3.
            if git_validation.check_if_filepath(self.git_repo) == False:
                # what to do if it's not a filepath:
                print("The filepath provided is not valid.")
                user_input = user_interaction.prompt_user('rq') # no search ([r]etry [q]uit)
                if user_input == 'r':
                    self.set_git_repo(user_interaction.get_user_input("Enter the full filepath to your git repository:\n"))
                elif user_input == 's':
                    print(f"'{user_input}' cannot be searched.")
                    pass
            else:
                # 4.
                if git_validation.check_git_repo(self.git_repo) == False:
                    # What to do if it is a filepath but not a repo:
                    print("Valid filepath, but is not a GIT repository.")
                    user_input = user_interaction.prompt_user('rsq') # all options ([r]etry [s]earch [q]uit)
                    if user_input == 'r':
                        self.set_git_repo(user_interaction.get_user_input("Enter the full filepath to your git repository:\n"))
                    elif user_input == 's':
                        found_repo = git_validation.search_values_manager(git_validation.search_for_git_repo(self.git_repo))
                        if found_repo == False:
                            pass
                        else:
                            self.set_git_repo(found_repo)
                else:
                    # valid filepath ✅ and valid git repo ✅
                    print(f"All tests passed.\n'")
                    self.write_git_repo_to_env()
                    break