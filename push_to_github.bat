@echo off
echo Pushing super admin files to GitHub...

git init
git config user.email "admin@example.com"
git config user.name "Admin"
git remote add origin https://github.com/kwikster285/email_marketing.git

echo Adding super admin files...
git add templates/super_admin/
git add sneat_app/
git add sneat_project/
git add static/
git add manage.py
git add requirements.txt
git add README.md
git add .gitignore
git add create_test_merchant.py
git add quick_test.py

echo Committing files...
git commit -m "Add super admin dashboard - merchant management, reports, settings"

echo Creating feature branch...
git checkout -b super-admin-feature

echo Pushing to GitHub...
git push -u origin super-admin-feature

echo Done! Check https://github.com/kwikster285/email_marketing/tree/super-admin-feature
pause
