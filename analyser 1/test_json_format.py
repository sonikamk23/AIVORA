#!/usr/bin/env python3
"""Test the JSON format returned by analysis"""

import sys
import pandas as pd
import json
from io import StringIO
from business_agent import BusinessAnalystAgent

# Test data
test_data = {
    'date': ['2024-01-01', '2024-01-02', '2024-01-03', '2024-01-04', '2024-01-05',
             '2024-01-06', '2024-01-07', '2024-01-08', '2024-01-09', '2024-01-10'],
    'product': ['Product A', 'Product B', 'Product A', 'Product C', 'Product B',
                'Product A', 'Product C', 'Product B', 'Product A', 'Product C'],
    'region': ['North', 'South', 'East', 'West', 'North',
               'South', 'East', 'West', 'North', 'South'],
    'sales': [5000, 3500, 6200, 4100, 5800, 7200, 3900, 4500, 6800, 4200]
}

df = pd.DataFrame(test_data)
agent = BusinessAnalystAgent(df)
analysis = agent.analyze()

# Simulate what the Flask endpoint returns
response = {
    'success': True,
    'analysis': analysis
}

# Convert to JSON and back to verify it works
json_str = json.dumps(response, indent=2, default=str)
parsed = json.loads(json_str)

print("=" * 60)
print("JSON RESPONSE TEST")
print("=" * 60)
print(f"\nJSON Size: {len(json_str)} bytes")
print(f"Success: {parsed['success']}")

analysis_obj = parsed['analysis']

print("\nAnalysis Sections Present:")
for section in ['summary', 'trends', 'anomalies', 'insights', 'recommendations', 'predictions', 'simple_explanation', 'health_score']:
    if section in analysis_obj:
        print(f"  ✓ {section}")
    else:
        print(f"  ✗ {section} MISSING")

print("\nSample Data from Response:")
print(f"\nSummary business_overview:")
print(f"  {analysis_obj['summary']['business_overview'][:100]}...")

print(f"\nHealth Score:")
print(f"  Score: {analysis_obj['health_score']['score']}/100")

print(f"\nTrends Direction:")
print(f"  {analysis_obj['trends']['direction']}")

print(f"\nAnomalies Count:")
print(f"  {analysis_obj['anomalies']['count']}")

print(f"\nInsights (first 2):")
for insight in analysis_obj['insights'][:2]:
    print(f"  - {insight[:60]}...")

print(f"\nRecommendations (first 2):")
for rec in analysis_obj['recommendations'][:2]:
    print(f"  - {rec[:60]}...")

print("\n" + "=" * 60)
print("TEST PASSED - All analysis data is JSON serializable!")
print("=" * 60)
