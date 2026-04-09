# 📊 Business Analytics AI Agent

A professional web application that uses AI to analyze business data and provide instant insights, trends, anomalies, recommendations, and predictions.

## Features

✨ **Complete Analytics Suite**
- 📊 Data Summary & Overview
- 📈 Trend Analysis (Growing/Declining/Stable)
- ⚠️ Anomaly Detection
- 🔍 Key Insights (Top products, regions, etc.)
- 💡 Actionable Recommendations
- 🔮 Future Predictions
- 🧸 Simple Explanations (for beginners)
- 🏆 Business Health Score (0-100)

🎯 **Easy to Use**
- Upload CSV/Excel files
- Paste data as JSON
- Try with sample data
- Beautiful, responsive UI

## Installation & Setup

### Step 1: Install Python Requirements

Open PowerShell in the project folder and run:

```powershell
pip install -r requirements.txt
```

### Step 2: Run the Application

```powershell
python app.py
```

The app will start at: **http://localhost:5000**

## How to Use

1. **Upload Your Data**
   - Click to upload a CSV or Excel file, or
   - Paste your data as JSON, or
   - Try the sample data

2. **Click "Analyze Now"**
   - The AI agent will process your data

3. **Review Results**
   - Read all insights and recommendations
   - Check the business health score
   - Understand future predictions

4. **Take Action**
   - Implement the suggested recommendations
   - Monitor trends over time

## Data Format

Your data should have columns like:
- `date` - When the transaction occurred
- `sales` or `revenue` - Amounts
- `product` - Product name
- `region` - Geographic region
- Any other relevant metrics

**Example CSV:**
```
date,product,region,sales
2024-01-01,Product A,North,5000
2024-01-02,Product B,South,3500
2024-01-03,Product A,East,6200
```

## Project Structure

```
analyser 1/
├── app.py                 # Flask web server
├── business_agent.py      # AI analysis engine
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Web interface
└── uploads/              # Temporary file uploads
```

## What Each Component Does

### `app.py` - Web Server
- Handles file uploads
- Processes JSON data
- Runs the analysis
- Returns results to the frontend

### `business_agent.py` - AI Analyst Agent
- Analyzes data patterns
- Calculates metrics
- Detects anomalies
- Generates insights and recommendations
- Calculates health score

### `index.html` - User Interface
- Beautiful, modern design
- File upload functionality
- Data visualization
- Results display

## Troubleshooting

**Port already in use?**
Edit `app.py` and change the port number:
```python
app.run(debug=True, port=5001)  # Change 5000 to another port
```

**File upload fails?**
Make sure the file is CSV or Excel format (max 16MB)

**No results showing?**
Check that your data has at least:
- A numeric column (sales, revenue, etc.)
- Enough rows (at least 5+ records)

## Advanced Configuration

Edit `business_agent.py` to customize:
- Anomaly detection sensitivity
- Health score thresholds
- Recommendation logic
- Prediction algorithms

## Next Steps (Optional Enhancements)

- [ ] Add database for storing analysis history
- [ ] Export reports to PDF
- [ ] Add real-time dashboard
- [ ] Integrate with APIs (Shopify, Google Analytics, etc.)
- [ ] Add machine learning predictions
- [ ] Multi-language support
- [ ] Mobile app version

---

**Built with ❤️ using Flask, Pandas, and AI Analytics**
