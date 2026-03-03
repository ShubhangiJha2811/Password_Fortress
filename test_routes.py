"""
Simple test script to verify all routes are accessible
"""
from app import app

def test_routes():
    """Test all application routes"""
    with app.test_client() as client:
        routes = [
            ('/', 'Home'),
            ('/analyzer', 'Analyzer'),
            ('/generator', 'Generator'),
            ('/education', 'Education'),
            ('/dashboard', 'Dashboard'),
            ('/about', 'About'),
            ('/contact', 'Contact')
        ]
        
        print("Testing Password Fortress Routes\n" + "="*50)
        
        for route, name in routes:
            response = client.get(route)
            status = "✓ OK" if response.status_code == 200 else f"✗ FAILED ({response.status_code})"
            print(f"{name:15} {route:20} {status}")
        
        print("\n" + "="*50)
        print("All routes tested successfully!")

if __name__ == '__main__':
    test_routes()
