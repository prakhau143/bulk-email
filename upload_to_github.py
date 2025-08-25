import os
import subprocess
import sys

def run_command(cmd, cwd=None):
    """Run a command and return the result"""
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
        print(f"Running: {cmd}")
        if result.stdout:
            print(f"Output: {result.stdout}")
        if result.stderr:
            print(f"Error: {result.stderr}")
        return result.returncode == 0
    except Exception as e:
        print(f"Exception running {cmd}: {e}")
        return False

def main():
    project_dir = r"c:\Users\Deepak\Downloads\sneat-1.0.0\sneat-django-converted"
    
    print("Starting GitHub upload process...")
    
    # Change to project directory
    os.chdir(project_dir)
    
    # Initialize git repository
    print("\n1. Initializing Git repository...")
    run_command("git init")
    
    # Configure git user
    print("\n2. Configuring Git user...")
    run_command('git config user.email "admin@example.com"')
    run_command('git config user.name "Admin"')
    
    # Add remote origin
    print("\n3. Adding remote origin...")
    run_command("git remote add origin https://github.com/kwikster285/email_marketing.git")
    
    # Add super admin files
    print("\n4. Adding super admin files...")
    files_to_add = [
        "templates/super_admin/",
        "sneat_app/",
        "sneat_project/",
        "static/",
        "manage.py",
        "requirements.txt",
        "README.md",
        ".gitignore"
    ]
    
    for file in files_to_add:
        if os.path.exists(file):
            run_command(f"git add {file}")
            print(f"Added: {file}")
        else:
            print(f"File not found: {file}")
    
    # Commit files
    print("\n5. Committing files...")
    run_command('git commit -m "Add super admin dashboard - merchant management, reports, settings"')
    
    # Create and switch to feature branch
    print("\n6. Creating feature branch...")
    run_command("git checkout -b super-admin-feature")
    
    # Push to GitHub
    print("\n7. Pushing to GitHub...")
    success = run_command("git push -u origin super-admin-feature")
    
    if success:
        print("\n✅ SUCCESS! Super admin files pushed to GitHub!")
        print("🔗 Check: https://github.com/kwikster285/email_marketing/tree/super-admin-feature")
    else:
        print("\n❌ FAILED! Please check the errors above.")
        print("You may need to:")
        print("1. Install Git: https://git-scm.com/download/win")
        print("2. Configure GitHub authentication")
        print("3. Check repository permissions")

if __name__ == "__main__":
    main()
