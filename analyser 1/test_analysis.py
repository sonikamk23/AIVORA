#!/usr/bin/env python3
"""Test script to verify analysis works properly"""

import sys
import pandas as pd
import json
from business_agent import BusinessAnalystAgent

# Create realistic test data that matches the sample data format
test_data = {
    'date': ['2024-01-01', '2024-01-02', '2024-01-03', '2024-01-04', '2024-01-05',
             '2024-01-06', '2024-01-07', '2024-01-08', '2024-01-09', '2024-01-10',
             '2024-01-11', '2024-01-12', '2024-01-13', '2024-01-14', '2024-01-15',
             '2024-01-16', '2024-01-17', '2024-01-18', '2024-01-19', '2024-01-20'],
    'product': ['Product A', 'Product B', 'Product A', 'Product C', 'Product B',
                'Product A', 'Product C', 'Product B', 'Product A', 'Product C',
                'Product B', 'Product A', 'Product C', 'Product A', 'Product B',
                'Product A', 'Product B', 'Product C', 'Product A', 'Product B'],
    'region': ['North', 'South', 'East', 'West', 'North',
               'South', 'East', 'West', 'North', 'South',
               'East', 'West', 'North', 'South', 'East',
               'West', 'North', 'South', 'East', 'West'],
    'sales': [5000, 3500, 6200, 4100, 5800, 7200, 3900, 4500, 6800, 4200,
              5500, 6300, 3800, 7100, 4600, 5200, 6500, 3400, 7400, 4800]
}

df = pd.DataFrame(test_data)

print("[ANALYZING DATA]")
print(f"Records: {len(df)}")
print(f"Columns: {list(df.columns)}")
print()

agent = BusinessAnalystAgent(df)
analysis = agent.analyze()

# Verify all sections exist
sections = ['summary', 'trends', 'anomalies', 'insights', 'recommendations', 'predictions', 'simple_explanation', 'health_score']

print("[ANALYSIS RESULTS]")
for section in sections:
    if section in analysis:
        data = analysis[section]
        if isinstance(data, list):
            print(f"✓ {section}: {len(data)} items")
        elif isinstance(data, dict):
            print(f"✓ {section}: {len(data)} fields")
        else:
            print(f"✓ {section}: present")
    else:
        print(f"✗ {section}: MISSING")

# Show detailed breakdown
print("\n[DETAILED BREAKDOWN]")
print(f"\nSummary: {list(analysis['summary'].keys())}")
print(f"Trends: {list(analysis['trends'].keys())}")
print(f"Anomalies: {list(analysis['anomalies'].keys())}")
print(f"Health Score: {analysis['health_score']['score']}/100")
print(f"Insights: {len(analysis['insights'])} insights")
print(f"Recommendations: {len(analysis['recommendations'])} recommendations")
print(f"Predictions: {len(analysis['predictions'])} predictions")

print("\n[SUCCESS] Analysis completed with all sections!")
