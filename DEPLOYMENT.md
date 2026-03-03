# Password Fortress - Deployment Guide

## 🚀 Deployment Options

### Option 1: Local Development Server

**Quick Start:**
```bash
python app.py
```

Access at: `http://localhost:5000`

**Custom Port:**
```python
# In app.py, change the last line to:
app.run(debug=True, port=8080, host='0.0.0.0')
```

---

### Option 2: Production WSGI Server (Gunicorn)

**Install Gunicorn:**
```bash
pip install gunicorn
```

**Run with Gunicorn:**
```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

**With more workers:**
```bash
gunicorn -w 8 -b 0.0.0.0:8000 --timeout 120 app:app
```

---

### Option 3: Heroku Deployment

**1. Create Procfile:**
```
web: gunicorn app:app
```

**2. Update requirements.txt:**
```bash
echo "gunicorn" >> requirements.txt
```

**3. Deploy:**
```bash
heroku create your-app-name
git push heroku main
heroku open
```

---

### Option 4: Docker Deployment

**Create Dockerfile:**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn

COPY . .

EXPOSE 8000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "app:app"]
```

**Build and Run:**
```bash
docker build -t password-fortress .
docker run -p 8000:8000 password-fortress
```

---

### Option 5: AWS Elastic Beanstalk

**1. Install EB CLI:**
```bash
pip install awsebcli
```

**2. Initialize:**
```bash
eb init -p python-3.11 password-fortress
```

**3. Create environment:**
```bash
eb create password-fortress-env
```

**4. Deploy:**
```bash
eb deploy
```

---

### Option 6: Google Cloud Run

**1. Create Dockerfile** (see Option 4)

**2. Build and push:**
```bash
gcloud builds submit --tag gcr.io/PROJECT-ID/password-fortress
```

**3. Deploy:**
```bash
gcloud run deploy password-fortress \
  --image gcr.io/PROJECT-ID/password-fortress \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

---

### Option 7: DigitalOcean App Platform

**1. Create app.yaml:**
```yaml
name: password-fortress
services:
- name: web
  github:
    repo: your-username/password-fortress
    branch: main
  run_command: gunicorn -w 4 app:app
  environment_slug: python
  instance_count: 1
  instance_size_slug: basic-xxs
```

**2. Deploy via DigitalOcean dashboard or CLI**

---

## 🔧 Production Configuration

### Environment Variables

Create a `.env` file:
```bash
FLASK_ENV=production
SECRET_KEY=your-secret-key-here
PORT=8000
```

**Update app.py:**
```python
import os
from dotenv import load_dotenv

load_dotenv()

app.secret_key = os.getenv('SECRET_KEY', secrets.token_hex(16))

if __name__ == "__main__":
    port = int(os.getenv('PORT', 5000))
    app.run(debug=False, port=port, host='0.0.0.0')
```

**Install python-dotenv:**
```bash
pip install python-dotenv
echo "python-dotenv" >> requirements.txt
```

---

## 🔒 Security Considerations

### Production Checklist

- [ ] Set `debug=False` in production
- [ ] Use strong `SECRET_KEY`
- [ ] Enable HTTPS/SSL
- [ ] Set up CORS if needed
- [ ] Configure rate limiting
- [ ] Add security headers
- [ ] Set up monitoring
- [ ] Configure logging
- [ ] Use environment variables
- [ ] Regular security updates

### Security Headers

Add to `app.py`:
```python
@app.after_request
def add_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    return response
```

### Rate Limiting

**Install Flask-Limiter:**
```bash
pip install Flask-Limiter
```

**Add to app.py:**
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route("/api/generate-password", methods=["POST"])
@limiter.limit("10 per minute")
def generate_password():
    # ... existing code
```

---

## 📊 Monitoring & Logging

### Basic Logging

Add to `app.py`:
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

@app.route("/")
def home():
    logger.info("Home page accessed")
    return render_template("home.html")
```

### Error Tracking

Consider integrating:
- Sentry for error tracking
- New Relic for performance monitoring
- Datadog for infrastructure monitoring

---

## 🌐 Domain & SSL

### Custom Domain

1. Purchase domain from registrar
2. Point DNS to your server IP
3. Configure web server (Nginx/Apache)
4. Set up SSL certificate

### Free SSL with Let's Encrypt

```bash
sudo apt-get install certbot python3-certbot-nginx
sudo certbot --nginx -d yourdomain.com
```

---

## 🔄 CI/CD Pipeline

### GitHub Actions Example

Create `.github/workflows/deploy.yml`:
```yaml
name: Deploy

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.11'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        python test_routes.py
        python test_api.py
    
    - name: Deploy to production
      run: |
        # Add your deployment commands here
```

---

## 📈 Performance Optimization

### Caching

Add Flask-Caching:
```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route("/")
@cache.cached(timeout=300)
def home():
    return render_template("home.html")
```

### CDN for Static Assets

Update templates to use CDN:
```html
<!-- Already using CDN for Font Awesome and Google Fonts -->
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
```

---

## 🧪 Pre-Deployment Testing

**Run all tests:**
```bash
python test_routes.py
python test_api.py
```

**Check for issues:**
```bash
python -m py_compile app.py
python -m py_compile strength_checker.py
```

---

## 📝 Deployment Checklist

- [ ] All tests passing
- [ ] Environment variables configured
- [ ] Debug mode disabled
- [ ] Secret key set
- [ ] Database configured (if using)
- [ ] Static files optimized
- [ ] Security headers added
- [ ] Rate limiting configured
- [ ] Logging set up
- [ ] Monitoring configured
- [ ] SSL certificate installed
- [ ] Domain configured
- [ ] Backup strategy in place
- [ ] Documentation updated

---

## 🆘 Troubleshooting

### Common Issues

**Port already in use:**
```bash
# Find process using port
lsof -i :5000
# Kill process
kill -9 <PID>
```

**Permission denied:**
```bash
# Use sudo or change port to > 1024
python app.py  # Uses port 5000 by default
```

**Module not found:**
```bash
pip install -r requirements.txt
```

---

## 📞 Support

For deployment issues:
- Check logs: `tail -f /var/log/app.log`
- Review error messages
- Verify all dependencies installed
- Check firewall settings
- Ensure correct Python version

---

**Password Fortress** - Ready for production deployment! 🚀
