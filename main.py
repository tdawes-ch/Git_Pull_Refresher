import os
import subprocess
from dotenv import load_dotenv
from codebase.env_manager import env_manager

git_repo_path = env_manager()
load_dotenv(git_repo_path.get_env_file(), override=True)

# Change to the repository directory

repo_path = os.environ.get('GIT_REPO')
os.chdir(repo_path)

# Quick validation
print(f"GIT pull will be performed on {repo_path}")

# Run git pull
print(f"Running GIT pull request...:")
try:
    result = subprocess.run(["git", "pull"], capture_output=True, text=True)
except Exception as e:
    print(f"Unknown error occurred while performing git pull: {e}\n Quitting program.")
    quit()

# Print output for feedback
print(result.stdout)
if result.returncode == 0:
    pass  # Git pull was successful, no further action needed
else:
    print("Git pull failed.")
    print("STDERR:", result.stderr)
    print("Return code:", result.returncode)

cont = input("Press enter to quit...")
