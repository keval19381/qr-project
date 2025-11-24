#!/usr/bin/env python3
"""
Verification script to check that all changes have been applied correctly
"""

import os
import json
import re

def check_config_json():
    """Check config.json for correct application name"""
    try:
        with open('config.json', 'r') as f:
            config = json.load(f)
        
        app_name = config.get('app', {}).get('name', '')
        if 'UNI-CORE' in app_name:
            print("✓ config.json: Application name updated correctly")
            return True
        else:
            print("✗ config.json: Application name not updated")
            return False
    except Exception as e:
        print(f"✗ config.json: Error reading file - {e}")
        return False

def check_frontend_files():
    """Check frontend files for correct naming"""
    checks = []
    
    # Check Navbar.jsx
    try:
        with open('frontend/src/components/Navbar.jsx', 'r') as f:
            content = f.read()
        
        if 'UNI-CORE' in content and 'St. Joseph' not in content:
            print("✓ Navbar.jsx: Branding updated correctly")
            checks.append(True)
        else:
            print("✗ Navbar.jsx: Branding not updated correctly")
            checks.append(False)
    except Exception as e:
        print(f"✗ Navbar.jsx: Error reading file - {e}")
        checks.append(False)
    
    # Check Home.jsx
    try:
        with open('frontend/src/pages/Home.jsx', 'r') as f:
            content = f.read()
        
        if 'UNI-CORE' in content and 'St. Joseph' not in content:
            print("✓ Home.jsx: Branding updated correctly")
            checks.append(True)
        else:
            print("✗ Home.jsx: Branding not updated correctly")
            checks.append(False)
    except Exception as e:
        print(f"✗ Home.jsx: Error reading file - {e}")
        checks.append(False)
    
    # Check index.html
    try:
        with open('frontend/public/index.html', 'r') as f:
            content = f.read()
        
        if 'UNI-CORE' in content and 'St. Joseph' not in content:
            print("✓ index.html: Branding updated correctly")
            checks.append(True)
        else:
            print("✗ index.html: Branding not updated correctly")
            checks.append(False)
    except Exception as e:
        print(f"✗ index.html: Error reading file - {e}")
        checks.append(False)
    
    # Check package.json
    try:
        with open('frontend/package.json', 'r') as f:
            package = json.load(f)
        
        name = package.get('name', '')
        if 'uni-core' in name:
            print("✓ package.json: Package name updated correctly")
            checks.append(True)
        else:
            print("✗ package.json: Package name not updated correctly")
            checks.append(False)
    except Exception as e:
        print(f"✗ package.json: Error reading file - {e}")
        checks.append(False)
    
    return all(checks)

def check_backend_config():
    """Check backend configuration for Supabase integration"""
    checks = []
    
    # Check app.py for Supabase connection logic
    try:
        with open('backend/app.py', 'r') as f:
            content = f.read()
        
        if 'SUPABASE_DB_URL' in content and 'psycopg2' in content:
            print("✓ app.py: Supabase integration present")
            checks.append(True)
        else:
            print("✗ app.py: Supabase integration missing")
            checks.append(False)
    except Exception as e:
        print(f"✗ app.py: Error reading file - {e}")
        checks.append(False)
    
    # Check vercel.json for environment variables
    try:
        with open('backend/vercel.json', 'r') as f:
            vercel_config = json.load(f)
        
        env_vars = vercel_config.get('env', {})
        if 'SUPABASE_DB_URL' in env_vars:
            print("✓ backend/vercel.json: Supabase environment variable configured")
            checks.append(True)
        else:
            print("✗ backend/vercel.json: Supabase environment variable missing")
            checks.append(False)
    except Exception as e:
        print(f"✗ backend/vercel.json: Error reading file - {e}")
        checks.append(False)
    
    return all(checks)

def check_documentation():
    """Check that documentation files exist and are updated"""
    checks = []
    
    # Check that VERCEL_DEPLOY.md exists
    if os.path.exists('VERCEL_DEPLOY.md'):
        print("✓ VERCEL_DEPLOY.md: Deployment guide created")
        checks.append(True)
    else:
        print("✗ VERCEL_DEPLOY.md: Deployment guide missing")
        checks.append(False)
    
    # Check that DEPLOYMENT_SUMMARY.md exists
    if os.path.exists('DEPLOYMENT_SUMMARY.md'):
        print("✓ DEPLOYMENT_SUMMARY.md: Summary document created")
        checks.append(True)
    else:
        print("✗ DEPLOYMENT_SUMMARY.md: Summary document missing")
        checks.append(False)
    
    # Check README.md for updates
    try:
        # README.md is in UTF-16 encoding
        with open('README.md', 'r', encoding='utf-16') as f:
            content = f.read()
        
        if 'UNI-CORE' in content and 'VERCEL_DEPLOY.md' in content:
            print("✓ README.md: Updated with new branding and deployment guide")
            checks.append(True)
        else:
            print("✗ README.md: Not updated correctly")
            checks.append(False)
    except Exception as e:
        print(f"✗ README.md: Error reading file - {e}")
        checks.append(False)
    
    return all(checks)

def main():
    """Main verification function"""
    print("Verifying UNI-CORE Attendance System changes...\n")
    
    all_checks = []
    
    print("1. Checking configuration files...")
    all_checks.append(check_config_json())
    
    print("\n2. Checking frontend files...")
    all_checks.append(check_frontend_files())
    
    print("\n3. Checking backend configuration...")
    all_checks.append(check_backend_config())
    
    print("\n4. Checking documentation...")
    all_checks.append(check_documentation())
    
    print("\n" + "="*50)
    if all(all_checks):
        print("✓ All checks passed! The application is ready for deployment.")
        print("\nNext steps:")
        print("1. Set your SUPABASE_DB_URL environment variable")
        print("2. Deploy to Vercel following VERCEL_DEPLOY.md")
        print("3. Test the deployment")
    else:
        print("✗ Some checks failed. Please review the errors above.")
    
    return all(all_checks)

if __name__ == "__main__":
    main()