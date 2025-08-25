import os
import zipfile
import shutil

def create_super_admin_package():
    """Create a zip package with only super admin related files"""
    
    base_dir = r"c:\Users\Deepak\Downloads\sneat-1.0.0\sneat-django-converted"
    output_dir = r"c:\Users\Deepak\Downloads\super_admin_package"
    
    # Create output directory
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)
    os.makedirs(output_dir)
    
    # Files and directories to include
    files_to_copy = [
        ("templates/super_admin/", "templates/super_admin/"),
        ("sneat_app/views.py", "sneat_app/views.py"),
        ("sneat_app/forms.py", "sneat_app/forms.py"),
        ("sneat_app/models.py", "sneat_app/models.py"),
        ("sneat_app/urls.py", "sneat_app/urls.py"),
        ("sneat_app/admin.py", "sneat_app/admin.py"),
        ("sneat_app/__init__.py", "sneat_app/__init__.py"),
        ("sneat_app/apps.py", "sneat_app/apps.py"),
        ("sneat_app/migrations/", "sneat_app/migrations/"),
        ("sneat_project/settings.py", "sneat_project/settings.py"),
        ("sneat_project/urls.py", "sneat_project/urls.py"),
        ("sneat_project/__init__.py", "sneat_project/__init__.py"),
        ("sneat_project/wsgi.py", "sneat_project/wsgi.py"),
        ("sneat_project/asgi.py", "sneat_project/asgi.py"),
        ("static/assets/", "static/assets/"),
        ("manage.py", "manage.py"),
        ("requirements.txt", "requirements.txt"),
        ("README.md", "README.md"),
        (".gitignore", ".gitignore"),
    ]
    
    print("Creating super admin package...")
    
    for src, dst in files_to_copy:
        src_path = os.path.join(base_dir, src)
        dst_path = os.path.join(output_dir, dst)
        
        if os.path.exists(src_path):
            # Create destination directory
            os.makedirs(os.path.dirname(dst_path), exist_ok=True)
            
            if os.path.isdir(src_path):
                shutil.copytree(src_path, dst_path, dirs_exist_ok=True)
                print(f"Copied directory: {src}")
            else:
                shutil.copy2(src_path, dst_path)
                print(f"Copied file: {src}")
        else:
            print(f"Not found: {src}")
    
    # Create zip file
    zip_path = r"c:\Users\Deepak\Downloads\super_admin_dashboard.zip"
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(output_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arc_name = os.path.relpath(file_path, output_dir)
                zipf.write(file_path, arc_name)
    
    print(f"\n✅ Package created: {zip_path}")
    print(f"📁 Files extracted to: {output_dir}")
    print("\nYou can now manually upload these files to GitHub:")
    print("1. Go to https://github.com/kwikster285/email_marketing")
    print("2. Create a new branch 'super-admin-feature'")
    print("3. Upload the files from the package directory")
    
    return output_dir, zip_path

if __name__ == "__main__":
    create_super_admin_package()
