#!/usr/bin/env python3
"""
Password Fortress - Easy Start Script
Run this script to start the application with helpful information
"""

import sys
import os

# Fix encoding for Windows
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

def print_banner():
    """Print welcome banner"""
    banner = """
    ===============================================================
    
                    PASSWORD FORTRESS
                                                           
             Professional Password Security Suite              
                                                           
    ===============================================================
    """
    print(banner)

def check_dependencies():
    """Check if required dependencies are installed"""
    print("Checking dependencies...")
    try:
        import flask
        print("   [OK] Flask installed")
        return True
    except ImportError:
        print("   [!] Flask not found")
        print("\nInstalling dependencies...")
        os.system(f"{sys.executable} -m pip install -r requirements.txt")
        return True

def print_info():
    """Print application information"""
    info = """
    Application Information:
    ===============================================================
    
    Server will start at: http://localhost:5000
    
    Available Pages:
       - Home Page:       http://localhost:5000/
       - Analyzer:        http://localhost:5000/analyzer
       - Generator:       http://localhost:5000/generator
       - Education:       http://localhost:5000/education
       - Dashboard:       http://localhost:5000/dashboard
       - About:           http://localhost:5000/about
       - Contact:         http://localhost:5000/contact
    
    API Endpoints:
       - POST /api/generate-password
       - POST /api/password-check
    
    Features:
       * Password strength analysis
       * Secure password generation
       * Security education
       * Analytics dashboard
       * Mobile responsive design
       * Privacy-first architecture
    
    ===============================================================
    
    Tips:
       - Press Ctrl+C to stop the server
       - Use Ctrl+Click on the URL to open in browser
       - Check QUICKSTART.md for more information
    
    ===============================================================
    """
    print(info)

def start_server():
    """Start the Flask application"""
    print("Starting Password Fortress...\n")
    
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n\nServer stopped. Thank you for using Password Fortress!")
    except Exception as e:
        print(f"\n[ERROR] Error starting server: {e}")
        print("\nTry running: python app.py")

def main():
    """Main function"""
    print_banner()
    
    if check_dependencies():
        print_info()
        start_server()
    else:
        print("\n[ERROR] Failed to install dependencies")
        print("Try manually: pip install -r requirements.txt")
        sys.exit(1)

if __name__ == "__main__":
    main()
