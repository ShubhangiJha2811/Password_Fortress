# Password Fortress - Quick Start Guide

## 🚀 Getting Started

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Modern web browser

### Installation

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   python app.py
   ```

3. **Access the Website**
   Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

## 📱 Features Available

### 🏠 Home Page (`/`)
- Modern landing page with animated hero section
- Feature overview cards
- Security statistics
- Essential security tips

### 🔍 Password Analyzer (`/analyzer`)
- Real-time password strength analysis
- Entropy calculation
- Crack time estimation
- SHA-256 hash generation with salt
- Detailed improvement suggestions

### 🔑 Password Generator (`/generator`)
- Cryptographically secure password generation
- Customizable length (4-128 characters)
- Character type selection
- Real-time strength analysis
- One-click copy to clipboard

### 🎓 Security Education (`/education`)
- Password fundamentals guide
- Common attack methods explained
- Security best practices
- Interactive entropy calculator
- Knowledge quiz

### 📊 Security Dashboard (`/dashboard`)
- Password analysis history
- Strength trend charts
- Security metrics visualization
- Personalized recommendations

### ℹ️ About Page (`/about`)
- Mission and values
- Technology overview
- Security commitments

### 📞 Contact Page (`/contact`)
- Contact form
- Multiple contact channels
- FAQ section

## 🎨 Key Features

- **Glass Morphism UI** - Modern, beautiful interface
- **Animated Backgrounds** - Floating shapes and smooth transitions
- **Fully Responsive** - Works on all devices
- **Privacy-First** - Client-side processing, no password storage
- **Interactive Charts** - Visual data representation with Chart.js
- **Mobile-Friendly** - Optimized for mobile devices

## 🔒 Security Notes

- All password analysis happens in your browser
- Passwords are never stored or transmitted
- Only anonymized metrics are tracked
- SHA-256 hashing with secure salt generation
- Cryptographically secure random generation

## 🛠️ Development

### File Structure
```
password-fortress/
├── app.py                 # Flask application
├── strength_checker.py    # Password analysis logic
├── main.py               # CLI version
├── gui.py                # GUI version (if needed)
├── requirements.txt      # Python dependencies
├── static/
│   └── style.css        # All styling
├── templates/
│   ├── home.html        # Landing page
│   ├── analyzer.html    # Password analyzer
│   ├── generator.html   # Password generator
│   ├── education.html   # Security education
│   ├── dashboard.html   # Security dashboard
│   ├── about.html       # About page
│   └── contact.html     # Contact page
└── common_passwords.txt # Common password list
```

### API Endpoints

- `POST /api/generate-password` - Generate secure passwords
- `POST /api/password-check` - Analyze password strength

### Customization

You can customize the application by:
- Modifying CSS variables in `static/style.css`
- Adjusting password strength criteria in `strength_checker.py`
- Adding new routes in `app.py`

## 📈 Usage Tips

1. **For Best Results**: Use passwords with 16+ characters
2. **Mix Character Types**: Combine uppercase, lowercase, numbers, and symbols
3. **Avoid Common Patterns**: Don't use dictionary words or personal information
4. **Unique Passwords**: Use different passwords for each account
5. **Enable 2FA**: Always use two-factor authentication when available

## 🐛 Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify the last line in `app.py`:
```python
app.run(debug=True, port=5001)
```

### Dependencies Not Installing
Make sure you have the latest pip:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Browser Compatibility
For best experience, use:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## 📝 License

This project is built for educational and security awareness purposes.

---

**Password Fortress** - Empowering digital security through professional-grade password tools.
