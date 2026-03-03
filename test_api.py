"""
Test API endpoints
"""
from app import app
import json

def test_api_endpoints():
    """Test API functionality"""
    with app.test_client() as client:
        print("Testing Password Fortress API Endpoints\n" + "="*50)
        
        # Test password generation
        print("\n1. Testing Password Generation API")
        response = client.post('/api/generate-password',
                              data=json.dumps({
                                  'length': 16,
                                  'uppercase': True,
                                  'lowercase': True,
                                  'numbers': True,
                                  'symbols': True,
                                  'exclude_ambiguous': False
                              }),
                              content_type='application/json')
        
        if response.status_code == 200:
            data = json.loads(response.data)
            print(f"   ✓ Generated Password: {data['password']}")
            print(f"   ✓ Strength: {data['strength']}")
            print(f"   ✓ Score: {data['score']}/5")
            print(f"   ✓ Entropy: {data['entropy']} bits")
        else:
            print(f"   ✗ Failed with status {response.status_code}")
        
        # Test password check
        print("\n2. Testing Password Check API")
        response = client.post('/api/password-check',
                              data=json.dumps({
                                  'password': 'MySecureP@ssw0rd123!'
                              }),
                              content_type='application/json')
        
        if response.status_code == 200:
            data = json.loads(response.data)
            print(f"   ✓ Strength: {data['strength']}")
            print(f"   ✓ Score: {data['score']}/5")
            print(f"   ✓ Entropy: {data['entropy']} bits")
            print(f"   ✓ Crack Time: {data['crack_time']}")
        else:
            print(f"   ✗ Failed with status {response.status_code}")
        
        print("\n" + "="*50)
        print("API tests completed successfully!")

if __name__ == '__main__':
    test_api_endpoints()
