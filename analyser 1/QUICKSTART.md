# 🚀 Quick Start Guide

## Option 1: Automatic Setup (Recommended)

**Windows Users:**
1. Double-click `run.bat` 
2. Wait for dependencies to install
3. Browser will open automatically at http://localhost:5000

## Option 2: Manual Setup

**Step 1: Install Dependencies**
```
pip install -r requirements.txt
```

**Step 2: Start the Server**
```
python app.py
```

**Step 3: Open in Browser**
- Go to: http://localhost:5000

---

## Using the Application

### 📁 Method 1: Upload a File
1. Click the upload area
2. Select `sample_data.csv` (included in the project)
3. Click "Analyze Now"

### 📋 Method 2: Paste Data
1. Click the "Paste Data" tab
2. Paste your JSON data
3. Click "Analyze Now"

### ⭐ Method 3: Try Sample Data
1. Click the "Try Sample" tab
2. Click "Analyze Now"

---

## What You'll See

After analysis, you'll get:
- 📊 **Summary** - Total sales, averages, key numbers
- 📈 **Trends** - Growing/declining/stable with percentage
- ⚠️ **Anomalies** - Unusual spikes or drops  
- 🔍 **Insights** - Top products, best regions
- 💡 **Recommendations** - What to do next
- 🔮 **Predictions** - What to expect next
- 🧸 **Simple Explanation** - Easy to understand summary
- 🏆 **Health Score** - Business health out of 100

---

## Troubleshooting

### ❌ "Port 5000 already in use"
Edit `app.py` line 14:
```python
app.run(debug=True, port=5001)  # Change to 5001 or any free port
```

### ❌ "ModuleNotFoundError: No module named 'flask'"
Run: `pip install -r requirements.txt`

### ❌ Nothing happens when I click "Analyze"
- Make sure your file is CSV or Excel
- Make sure your data has numeric columns
- Check the browser console (F12) for errors

---

## Sample Data Format

Your CSV should look like this:

```
date,product,region,sales
2024-01-01,Product A,North,5000
2024-01-02,Product B,South,3500
```

**Required columns:**
- At least one numeric column (sales, revenue, etc.)

**Optional columns:**
- date, product, region, category, or any business metric

---

## Next Steps

1. ✅ Run the app and test with sample data
2. ✅ Prepare your own business data
3. ✅ Upload and analyze
4. ✅ Read insights and recommendations
5. ✅ Make business decisions!

---

**Questions?** Check README.md for more details.
