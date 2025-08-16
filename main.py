import os
import subprocess
from datetime import datetime
import tkinter as tk
from tkinter import filedialog, messagebox

def push_project():
    project_path = path_var.get()
    repo_url = repo_var.get()

    if not project_path or not repo_url:
        messagebox.showerror("Error", "Please provide both project path and repo URL.")
        return

    try:
        os.chdir(project_path)

        # Initialize Git if not already
        if not os.path.exists(os.path.join(project_path, ".git")):
            subprocess.run(["git", "init"], check=True)

        # Add remote if it doesn't exist
        remotes = subprocess.check_output(["git", "remote"]).decode().splitlines()
        if "origin" not in remotes:
            subprocess.run(["git", "remote", "add", "origin", repo_url], check=True)

        # Add all files
        subprocess.run(["git", "add", "."], check=True)

        # Commit with timestamp (ignore if nothing to commit)
        commit_message = f"Update {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        try:
            subprocess.run(["git", "commit", "-m", commit_message], check=True)
        except subprocess.CalledProcessError:
            # Nothing to commit
            pass

        # Detect current branch dynamically (default to main if empty)
        current_branch = subprocess.check_output(["git", "branch", "--show-current"]).decode().strip()
        if not current_branch:
            current_branch = "main"
            subprocess.run(["git", "branch", "-M", current_branch], check=True)

        # Push to GitHub
        subprocess.run(["git", "push", "-u", "origin", current_branch], check=True)

        messagebox.showinfo("Success", f"Project pushed to GitHub successfully!\nBranch: {current_branch}")

    except subprocess.CalledProcessError as e:
        messagebox.showerror("Git Error", f"An error occurred:\n{e}")

def browse_folder():
    folder = filedialog.askdirectory()
    if folder:
        path_var.set(folder)

# GUI Setup
root = tk.Tk()
root.title("GitHub Auto Pusher")
root.geometry("500x220")

path_var = tk.StringVar()
repo_var = tk.StringVar()

tk.Label(root, text="Project Folder:").pack(pady=5)
tk.Entry(root, textvariable=path_var, width=60).pack()
tk.Button(root, text="Browse", command=browse_folder).pack(pady=5)

tk.Label(root, text="GitHub Repo URL:").pack(pady=5)
tk.Entry(root, textvariable=repo_var, width=60).pack()

tk.Button(root, text="Push to GitHub", command=push_project, bg="green", fg="white").pack(pady=20)

root.mainloop()
