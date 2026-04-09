# 📋 System Requirements & Installation

## System Requirements

### Minimum Requirements
- **OS**: Windows 7 or later, macOS 10.12+, or Linux
- **Python**: 3.7 or higher
- **RAM**: 2GB minimum (4GB+ recommended)
- **Disk Space**: 500MB for dependencies
- **Browser**: Chrome, Firefox, Safari, or Edge (any modern browser)

### Recommended
- **Python**: 3.10 or higher
- **RAM**: 8GB
- **CPU**: Multi-core processor

---

## Installation Steps

### Step 1: Install Python
Download from https://www.python.org/downloads/
- Check "Add Python to PATH" during installation

### Step 2: Verify Python Installation
```powershell
python --version
pip --version
```

### Step 3: Navigate to Project Directory
```powershell
cd "c:\Users\welcome\OneDrive\Desktop\analyser 1"
```

### Step 4: Install Dependencies
```powershell
pip install -r requirements.txt
```

This installs:
- **Flask 3.0.0** - Web framework
- **pandas 2.0.3** - Data analysis
- **numpy 1.24.3** - Numerical computing
- **Werkzeug 3.0.0** - WSGI utility library

### Step 5: Run the Application
```powershell
python app.py
```

### Step 6: Open in Browser
Navigate to: **http://localhost:5000**

---

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| Flask | 3.0.0 | Web server framework |
| pandas | 2.0.3 | Data analysis and processing |
| numpy | 1.24.3 | Numerical computations |
| Werkzeug | 3.0.0 | Web utilities |
| python-dateutil | 2.8.2 | Date utilities |

**Total Installation Size**: ~100-200MB

---

## Troubleshooting Installation

### Issue: "python: command not found"
**Solution**: 
1. Reinstall Python
2. Make sure "Add Python to PATH" is checked
3. Restart your terminal after installation

### Issue: "ModuleNotFoundError"
**Solution**: 
```powershell
pip install --upgrade -r requirements.txt
```

### Issue: "Port 5000 already in use"
**Solution**: 
1. Edit `app.py` and change port number
2. Or kill the process using port 5000:
   ```powershell
   netstat -ano | findstr :5000
   taskkill /PID <PID> /F
   ```

### Issue: "Permission denied"
**Solution**: 
Run PowerShell as Administrator:
1. Right-click PowerShell
2. Select "Run as Administrator"
3. Run the installation commands

---

## File Uploads

### File Limits
- **Maximum file size**: 16MB
- **Supported formats**: CSV, XLSX, XLS
- **Upload location**: `uploads/` folder (auto-created)

### Upload Directory
Files are stored in: `c:\Users\welcome\OneDrive\Desktop\analyser 1\uploads\`

### Cleaning Up
To clear old uploads:
```powershell
Remove-Item uploads/* -Force
```

---

## Firewall & Security

### Local Network Access
If you want to access from another computer:

1. Find your computer's local IP:
```powershell
ipconfig
```

2. Edit `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

3. Access from other PC: `http://<YOUR_IP>:5000`

**Warning**: Only do this on trusted networks!

---

## Browser Compatibility

| Browser | Version | Status |
|---------|---------|--------|
| Chrome | 90+ | ✅ Full Support |
| Firefox | 88+ | ✅ Full Support |
| Safari | 14+ | ✅ Full Support |
| Edge | 90+ | ✅ Full Support |
| Opera | 76+ | ✅ Full Support |
| Internet Explorer | Any | ❌ Not Supported |

---

## Performance Tips

### For Large Files (5000+ rows)
1. Close unnecessary applications
2. Use SSD for faster file processing
3. Have at least 4GB RAM free

### For Better Analysis
1. Clean data before uploading (remove blank rows)
2. Use consistent date formats
3. Ensure numeric columns don't have text values

---

## Getting Help

### Check These Files First
1. `README.md` - Complete documentation
2. `QUICKSTART.md` - Quick setup guide
3. `FEATURES.md` - Feature details
4. Browser Console - F12 for error messages

### Common Issues
- Blank results → Check column names (case-sensitive)
- File won't upload → File too large or wrong format
- Errors → Check browser console (F12)

---

## Uninstalling

To completely remove:

```powershell
# Remove the project folder
Remove-Item "c:\Users\welcome\OneDrive\Desktop\analyser 1" -Recurse -Force

# Or keep the folder but remove Python environment
deactivate  # If in virtual environment
```

---

**Last Updated**: 2024
**Version**: 1.0
**Status**: Production Ready ✅
