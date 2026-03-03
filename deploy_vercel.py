#!/usr/bin/env python3
"""
Password Fortress - Vercel Deployment Helper
Checks prerequisites and guides through deployment
"""

import os
import sys
import subprocess

def print_banner():
    """Print deployment banner"""
    banner = """
    ===============================================================
    
              PASSWORD FORTRESS - VERCEL DEPLOYMENT
                                                           
                   Deploy to the Cloud in Minutes!              
                                                           
    ===============================================================
    """
    print(banner)

def check_vercel_cli():
    """Check if Vercel CLI is installed"""
    print("Checking for Vercel CLI...")
    try:
        result = subprocess.run(['vercel', '--version'], 
                              capture_output=True, 
                              text=True)
        if result.returncode == 0:
            print(f"   [OK] Vercel CLI installed: {result.stdout.strip()}")
            return True
        else:
            print("   [!] Vercel CLI not found")
            return False
    except FileNotFoundError:
        print("   [!] Vercel CLI not found")
        return False

def install_vercel_cli():
    """Guide user to install Vercel CLI"""
    print("\nVercel CLI is required for deployment.")
    print("\nInstallation options:")
    print("  1. npm install -g vercel")
    print("  2. yarn global add vercel")
    print("  3. pnpm add -g vercel")
    print("\nOr deploy via GitHub:")
    print("  1. Push code to GitHub")
    print("  2. Import project at vercel.com")
    print("\nFor more info, visit: https://vercel.com/docs/cli")

def check_files():
    """Check if required files exist"""
    print("\nChecking required files...")
    required_files = [
        'app.py',
        'requirements.txt',
        'vercel.json',
        'static/style.css',
        'templates/home.html'
    ]
    
    all_present = True
    for file in required_files:
        if os.path.exists(file):
            print(f"   [OK] {file}")
        else:
            print(f"   [!] Missing: {file}")
            all_present = False
    
    return all_present

def show_deployment_options():
    """Show deployment options"""
    print("\n" + "="*60)
    print("DEPLOYMENT OPTIONS")
    print("="*60)
    
    print("\nOption 1: Deploy via Vercel CLI")
    print("  Command: vercel")
    print("  Best for: Quick deployments, testing")
    
    print("\nOption 2: Deploy to Production")
    print("  Command: vercel --prod")
    print("  Best for: Production deployments")
    
    print("\nOption 3: Deploy via GitHub")
    print("  Steps:")
    print("    1. Push code to GitHub")
    print("    2. Go to vercel.com")
    print("    3. Import your repository")
    print("  Best for: Automatic deployments on push")
    
    print("\n" + "="*60)

def deploy_now():
    """Ask if user wants to deploy now"""
    print("\nWould you like to deploy now? (y/n): ", end='')
    choice = input().lower().strip()
    
    if choice == 'y':
        print("\nStarting deployment...")
        print("Running: vercel")
        print("\nFollow the prompts to complete deployment.")
        print("-" * 60)
        
        try:
            subprocess.run(['vercel'], check=True)
            print("\n" + "="*60)
            print("DEPLOYMENT SUCCESSFUL!")
            print("="*60)
            print("\nYour app is now live!")
            print("\nNext steps:")
            print("  - Test all pages")
            print("  - Check API endpoints")
            print("  - Add custom domain (optional)")
            print("  - Set up environment variables (optional)")
        except subprocess.CalledProcessError:
            print("\n[!] Deployment failed. Check the error messages above.")
        except KeyboardInterrupt:
            print("\n\nDeployment cancelled.")
    else:
        print("\nNo problem! Deploy when you're ready with: vercel")

def show_post_deployment():
    """Show post-deployment information"""
    print("\n" + "="*60)
    print("POST-DEPLOYMENT CHECKLIST")
    print("="*60)
    print("\n1. Test your deployment:")
    print("   - Visit your Vercel URL")
    print("   - Test all 7 pages")
    print("   - Try the password analyzer")
    print("   - Try the password generator")
    
    print("\n2. Optional configurations:")
    print("   - Add custom domain")
    print("   - Set environment variables")
    print("   - Configure analytics")
    
    print("\n3. Useful commands:")
    print("   vercel logs       - View deployment logs")
    print("   vercel ls         - List deployments")
    print("   vercel open       - Open in browser")
    print("   vercel --prod     - Deploy to production")
    
    print("\n" + "="*60)

def main():
    """Main function"""
    print_banner()
    
    # Check files
    if not check_files():
        print("\n[!] Some required files are missing.")
        print("Make sure you're in the project root directory.")
        sys.exit(1)
    
    print("\n[OK] All required files present!")
    
    # Check Vercel CLI
    has_vercel = check_vercel_cli()
    
    if not has_vercel:
        install_vercel_cli()
        print("\nAfter installing Vercel CLI, run this script again.")
        sys.exit(0)
    
    # Show options
    show_deployment_options()
    
    # Deploy
    deploy_now()
    
    # Post-deployment info
    show_post_deployment()
    
    print("\nFor detailed instructions, see: VERCEL_DEPLOYMENT.md")
    print("\nHappy deploying! 🚀")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nScript cancelled. Goodbye!")
        sys.exit(0)
