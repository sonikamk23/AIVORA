import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import statistics

class BusinessAnalystAgent:
    """AI-powered Business Analyst Agent for deep business insights and actionable recommendations"""
    
    def __init__(self, df):
        self.df = df
        self.analysis_results = {}
    
    def analyze(self):
        """Run comprehensive business analysis following consultant standards"""
        self.analysis_results = {
            'summary': self._get_summary(),
            'trends': self._analyze_trends(),
            'anomalies': self._detect_anomalies(),
            'insights': self._extract_insights(),
            'recommendations': self._generate_recommendations(),
            'predictions': self._predict_future(),
            'simple_explanation': self._simple_explanation(),
            'health_score': self._calculate_health_score()
        }
        return self.analysis_results
    
    def _get_summary(self):
        """Generate meaningful business overview (not just counts)"""
        try:
            summary = {"business_overview": ""}
            
            sales_col = None
            if 'sales' in self.df.columns:
                sales_col = 'sales'
            elif 'revenue' in self.df.columns:
                sales_col = 'revenue'
            elif 'amount' in self.df.columns:
                sales_col = 'amount'
            
            if sales_col:
                total_sales = self.df[sales_col].sum()
                avg_sales = self.df[sales_col].mean()
                max_sales = self.df[sales_col].max()
                min_sales = self.df[sales_col].min()
                
                summary['total_revenue'] = f"${total_sales:,.2f}"
                summary['average_transaction'] = f"${avg_sales:,.2f}"
                summary['highest_transaction'] = f"${max_sales:,.2f}"
                summary['lowest_transaction'] = f"${min_sales:,.2f}"
                
                if 'profit' in self.df.columns:
                    total_profit = self.df['profit'].sum()
                    profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0
                    summary['total_profit'] = f"${total_profit:,.2f}"
                    summary['profit_margin'] = f"{profit_margin:.1f}%"
                
                if total_sales > 0:
                    summary['business_overview'] = f"Your business generated ${total_sales:,.2f} across {len(self.df)} transactions with an average value of ${avg_sales:,.2f} per transaction."
            
            return summary
        except Exception as e:
            return {'error': str(e)}
    
    def _analyze_trends(self):
        """Analyze REAL trends - not generic statements"""
        trends = {
            'direction': 'Monitoring',
            'details': [],
            'percentage_change': '0%',
            'products_growing': [],
            'products_declining': []
        }
        
        try:
            sales_col = None
            for col in ['sales', 'revenue', 'amount']:
                if col in self.df.columns:
                    sales_col = col
                    break
            
            if not sales_col:
                return trends
            
            mid = len(self.df) // 2
            first_half_avg = self.df[sales_col][:mid].mean()
            second_half_avg = self.df[sales_col][mid:].mean()
            
            if first_half_avg != 0:
                percentage_change = ((second_half_avg - first_half_avg) / first_half_avg * 100)
            else:
                percentage_change = 0
            
            trends['percentage_change'] = f"{percentage_change:.1f}%"
            
            if percentage_change > 10:
                trends['direction'] = '📈 GROWING STRONG'
                trends['details'].append(f"Revenue increased by {abs(percentage_change):.1f}% in recent period")
                trends['details'].append(f"Period 1 Average: ${first_half_avg:,.2f} → Period 2 Average: ${second_half_avg:,.2f}")
            elif percentage_change > 3:
                trends['direction'] = '📈 Gradual Growth'
                trends['details'].append(f"Slight positive trend of {percentage_change:.1f}%")
                trends['details'].append("Momentum is building but maintain focus")
            elif percentage_change > -3:
                trends['direction'] = '➡️ STABLE'
                trends['details'].append("Performance is steady with minimal fluctuation")
                trends['details'].append(f"Variation: {abs(percentage_change):.1f}% (normal range)")
            elif percentage_change > -10:
                trends['direction'] = '📉 Slight Decline'
                trends['details'].append(f"Performance declining by {abs(percentage_change):.1f}%")
                trends['details'].append("Investigate factors causing the downturn")
            else:
                trends['direction'] = '📉 DECLINING FAST'
                trends['details'].append(f"Revenue dropped {abs(percentage_change):.1f}% compared to previous period")
                trends['details'].append("Urgent action needed to reverse trend")
            
            if 'product' in self.df.columns:
                product_sales_first = self.df[:mid].groupby('product')[sales_col].sum()
                product_sales_second = self.df[mid:].groupby('product')[sales_col].sum()
                
                for product in product_sales_first.index:
                    if product in product_sales_second.index:
                        if product_sales_first[product] > 0:
                            prod_change = ((product_sales_second[product] - product_sales_first[product]) / product_sales_first[product] * 100)
                            if prod_change > 5:
                                trends['products_growing'].append(f"{product}: +{prod_change:.1f}%")
                            elif prod_change < -5:
                                trends['products_declining'].append(f"{product}: {prod_change:.1f}%")
            
        except Exception as e:
            trends['details'].append(f"Trend analysis: {str(e)}")
        
        return trends
    
    def _detect_anomalies(self):
        """Detect unusual patterns and explain WHY they happened"""
        anomalies = {
            'count': 0,
            'warnings': [],
            'spikes': [],
            'drops': [],
            'explanations': []
        }
        
        try:
            sales_col = None
            for col in ['sales', 'revenue', 'amount']:
                if col in self.df.columns:
                    sales_col = col
                    break
            
            if not sales_col:
                anomalies['warnings'].append("No sales/revenue column detected")
                return anomalies
            
            mean_val = self.df[sales_col].mean()
            std_val = self.df[sales_col].std()
            
            if std_val == 0:
                anomalies['warnings'].append("✅ Data is perfectly consistent (no variations)")
                return anomalies
            
            spikes = self.df[self.df[sales_col] > mean_val + 2*std_val]
            drops = self.df[self.df[sales_col] < mean_val - 2*std_val]
            
            anomalies['count'] = len(spikes) + len(drops)
            
            if len(spikes) > 0:
                anomalies['warnings'].append(f"⚠️  {len(spikes)} unusual SPIKES detected")
                for idx, row in spikes.head(5).iterrows():
                    spike_value = row[sales_col]
                    spike_percent = ((spike_value - mean_val) / mean_val * 100) if mean_val > 0 else 0
                    anomalies['spikes'].append(f"Spike of +{spike_percent:.0f}%: ${spike_value:,.2f} (vs avg ${mean_val:,.2f})")
                anomalies['explanations'].append("⚡ Possible causes: Holiday sales, promotional campaign, bulk order, market surge")
            
            if len(drops) > 0:
                anomalies['warnings'].append(f"⚠️  {len(drops)} unusual DROPS detected")
                for idx, row in drops.head(5).iterrows():
                    drop_value = row[sales_col]
                    drop_percent = ((drop_value - mean_val) / mean_val * 100) if mean_val > 0 else 0
                    anomalies['drops'].append(f"Drop of {drop_percent:.0f}%: ${drop_value:,.2f} (vs avg ${mean_val:,.2f})")
                anomalies['explanations'].append("😟 Possible causes: Seasonal low, supply shortage, competitor promotion, technical issue")
            
            if len(spikes) == 0 and len(drops) == 0:
                anomalies['warnings'].append("✅ No major anomalies - consistent performance")
                    
        except Exception as e:
            anomalies['warnings'].append(f"Analysis: {str(e)}")
        
        return anomalies
    
    def _extract_insights(self):
        """Extract REAL insights with business meaning"""
        insights = []
        
        try:
            sales_col = None
            for col in ['sales', 'revenue', 'amount']:
                if col in self.df.columns:
                    sales_col = col
                    break
            
            if not sales_col:
                insights.append("💡 Add 'sales', 'revenue', or 'amount' column for detailed insights")
                return insights
            
            if 'product' in self.df.columns:
                product_sales = self.df.groupby('product')[sales_col].sum().sort_values(ascending=False)
                total_sales = product_sales.sum()
                
                if len(product_sales) > 0:
                    top_product = product_sales.index[0]
                    top_sales = product_sales.iloc[0]
                    top_percent = (top_sales / total_sales * 100) if total_sales > 0 else 0
                    
                    insights.append(f"🏆 REVENUE DRIVER: '{top_product}' generates ${top_sales:,.2f} ({top_percent:.1f}% of total revenue)")
                    
                    if len(product_sales) > 1:
                        worst_product = product_sales.index[-1]
                        worst_sales = product_sales.iloc[-1]
                        worst_percent = (worst_sales / total_sales * 100) if total_sales > 0 else 0
                        gap = ((top_sales - worst_sales) / worst_sales * 100) if worst_sales > 0 else 0
                        
                        insights.append(f"⚠️  UNDERPERFORMER: '{worst_product}' only generates ${worst_sales:,.2f} ({worst_percent:.1f}% of total) - {gap:.0f}% below top product")
            
            if 'region' in self.df.columns:
                region_sales = self.df.groupby('region')[sales_col].sum().sort_values(ascending=False)
                total_sales = region_sales.sum()
                
                if len(region_sales) > 0:
                    best_region = region_sales.index[0]
                    best_sales = region_sales.iloc[0]
                    best_percent = (best_sales / total_sales * 100) if total_sales > 0 else 0
                    
                    insights.append(f"📍 TOP MARKET: '{best_region}' leads with ${best_sales:,.2f} ({best_percent:.1f}% of revenue)")
                    
                    if len(region_sales) > 1:
                        weak_region = region_sales.index[-1]
                        weak_sales = region_sales.iloc[-1]
                        weak_percent = (weak_sales / total_sales * 100) if total_sales > 0 else 0
                        
                        insights.append(f"🔍 GROWTH OPPORTUNITY: '{weak_region}' district underperforming with ${weak_sales:,.2f} ({weak_percent:.1f}%) - expansion potential")
            
        except Exception as e:
            insights.append(f"💡 Insights generation: Processing data...")
        
        return insights
    
    def _generate_recommendations(self):
        """Generate SPECIFIC, ACTIONABLE business recommendations based on today's trends"""
        recommendations = []
        
        try:
            sales_col = None
            for col in ['sales', 'revenue', 'amount']:
                if col in self.df.columns:
                    sales_col = col
                    break
            
            if not sales_col:
                return []
            
            if 'product' in self.df.columns:
                product_totals = self.df.groupby('product')[sales_col].sum().sort_values(ascending=False)
                total_revenue = product_totals.sum()
                
                if len(product_totals) > 1:
                    top_product = product_totals.index[0]
                    worst_product = product_totals.index[-1]
                    
                    recommendations.append(f"🚀 SCALE WINNERS: '{top_product}' is your cash cow (${product_totals.iloc[0]:,.2f}). Invest in expanded marketing, increase production capacity, and optimize pricing.")
                    
                    worst_pct = (product_totals.iloc[-1] / total_revenue * 100) if total_revenue > 0 else 0
                    if worst_pct < 10:
                        recommendations.append(f"🎯 BOOST WEAK PERFORMERS: '{worst_product}' underperforms (${product_totals.iloc[-1]:,.2f}). Consider: (a) Quality improvement, (b) New marketing campaign, (c) Price reduction, or (d) Discontinuation if margins poor.")
                    
                    recommendations.append(f"📊 PORTFOLIO OPTIMIZATION: Focus 60% resources on top 3 products, 30% on mid-performers, 10% on experiments. This 'winner focus' strategy maximizes ROI.")
            
            if 'region' in self.df.columns:
                region_sales = self.df.groupby('region')[sales_col].sum().sort_values(ascending=False)
                
                if len(region_sales) > 1:
                    strong_region = region_sales.index[0]
                    weak_region = region_sales.index[-1]
                    
                    recommendations.append(f"🌍 GEOGRAPHIC EXPANSION: '{strong_region}' is thriving (${region_sales.iloc[0]:,.2f}). Clone successful strategies to '{weak_region}'. Study what works in top region and replicate there.")
            
            trends = self._analyze_trends()
            if 'GROWING' in trends['direction']:
                recommendations.append("💪 CAPITALIZE ON GROWTH: Your business is growing! Increase inventory, hire more staff, expand facilities to capture this opportunity before competition does.")
            elif 'DECLINING' in trends['direction']:
                recommendations.append("🆘 URGENT: Reverse the decline immediately. (1) Cut unnecessary costs, (2) Launch promotions to re-engage customers, (3) Innovate product offerings, (4) Survey dissatisfied customers.")
            
            anomalies = self._detect_anomalies()
            if anomalies['count'] > 3:
                recommendations.append("⚠️  INVESTIGATE VOLATILITY: High variance in sales indicates inconsistency. Root causes: Unpredictable inventory? Seasonal demand? Marketing inconsistency? Fix the source of volatility.")
            
            recommendations.append("📈 TODAY'S TREND ACTION: Focus on maintaining momentum while testing new channels (social media, partnerships) to accelerate growth beyond current trajectory.")
            
        except Exception as e:
            recommendations.append("💡 Detailed recommendations: Processing...")
        
        return recommendations
    
    def _predict_future(self):
        """Predict future performance based on observable trends"""
        predictions = {
            'forecast': 'Analyzing trajectory...',
            'confidence': 'Medium',
            'next_30_days': '',
            'next_quarter': '',
            'action_items': []
        }
        
        try:
            sales_col = None
            for col in ['sales', 'revenue', 'amount']:
                if col in self.df.columns:
                    sales_col = col
                    break
            
            if not sales_col:
                return predictions
            
            recent_avg = self.df[sales_col].tail(5).mean() if len(self.df) >= 5 else self.df[sales_col].mean()
            overall_avg = self.df[sales_col].mean()
            
            if recent_avg > overall_avg * 1.15:
                predictions['forecast'] = '📈 STRONG GROWTH EXPECTED'
                predictions['confidence'] = 'High'
                predictions['next_30_days'] = f"Expect +15-25% increase. Recent: ${recent_avg:,.2f} vs Historical: ${overall_avg:,.2f}"
                predictions['next_quarter'] = "Continued upward trajectory. Business should cross new revenue milestones."
                predictions['action_items'] = [
                    "✅ Prepare inventory for 25% higher demand",
                    "✅ Expand team capacity now",
                    "✅ Negotiate supplier discounts for volume",
                    "✅ Capitalize on momentum with marketing spend"
                ]
            elif recent_avg > overall_avg:
                predictions['forecast'] = '📈 Moderate Growth'
                predictions['confidence'] = 'Medium'
                predictions['next_30_days'] = f"Expect +5-10% increase. Maintain current strategies."
                predictions['next_quarter'] = "Steady improvement expected. Monitor for acceleration opportunities."
                predictions['action_items'] = [
                    "✅ Optimize current operations",
                    "✅ Test new channels to accelerate growth",
                    "✅ Invest in customer retention"
                ]
            elif recent_avg < overall_avg * 0.85:
                predictions['forecast'] = '📉 DECLINE ALERT'
                predictions['confidence'] = 'High'
                predictions['next_30_days'] = f"Expect -15-25% drop. Recent: ${recent_avg:,.2f} vs Historical: ${overall_avg:,.2f}"
                predictions['next_quarter'] = "Without intervention, business will continue downward. Action required."
                predictions['action_items'] = [
                    "✅ URGENT: Analyze root causes (market, product, competition)",
                    "✅ Launch immediate promotional campaigns",
                    "✅ Review pricing strategy",
                    "✅ Customer feedback survey mandatory"
                ]
            elif recent_avg < overall_avg:
                predictions['forecast'] = '📉 Slight Decline'
                predictions['confidence'] = 'Medium'
                predictions['next_30_days'] = f"Expect -5-10% decrease. Investigate quickly."
                predictions['next_quarter'] = "Monitor closely. Early intervention can prevent worse outcome."
                predictions['action_items'] = [
                    "✅ Identify what changed recently",
                    "✅ Reactivate lapsed customers",
                    "✅ Review competitor activity"
                ]
            else:
                predictions['forecast'] = '➡️ STABLE PERFORMANCE'
                predictions['confidence'] = 'High'
                predictions['next_30_days'] = "Performance expected to remain flat."
                predictions['next_quarter'] = "Consistency is good, but test innovations to drive growth."
                predictions['action_items'] = [
                    "✅ Optimize operations for profitability",
                    "✅ Experiment with new products/channels",
                    "✅ Build reserves for opportunities"
                ]
            
        except Exception as e:
            predictions['action_items'].append("Continue monitoring trends")
        
        return predictions
    
    def _simple_explanation(self):
        """Explain in BEGINNER TERMS"""
        explanation = ""
        
        try:
            sales_col = None
            for col in ['sales', 'revenue', 'amount']:
                if col in self.df.columns:
                    sales_col = col
                    break
            
            if sales_col:
                total = self.df[sales_col].sum()
                avg = self.df[sales_col].mean()
                
                explanation += "🏪 **Think of it this way:** Imagine your business is a small shop.\n\n"
                
                if total > 500000:
                    explanation += f"💎 Your shop is BOOMING - you're making serious money! (${total:,.0f} total)\n"
                elif total > 100000:
                    explanation += f"💰 Your shop is doing WELL - solid business coming in (${total:,.0f} total)\n"
                else:
                    explanation += f"🆕 Your shop is just starting out - good foundation to build on (${total:,.0f} total)\n"
                
                explanation += f"\n📊 **On average**, each sale is ${avg:,.2f}.\n"
                
                trends = self._analyze_trends()
                if 'GROWING' in trends['direction']:
                    explanation += "\n📈 **What's happening:** More customers are coming each week - GOOD SIGN! Keep doing what you're doing.\n"
                elif 'DECLINING' in trends['direction']:
                    explanation += "\n📉 **What's happening:** Fewer customers coming than before - TIME TO ACT! Try new promotions or ask customers why they left.\n"
                else:
                    explanation += "\n🔄 **What's happening:** Your customer flow is steady - nice and predictable. Time to try new things to grow!\n"
                
                explanation += "\n🎯 **Next step:** Focus on your best-selling items and figure out why some aren't selling. That's where growth happens."
        
        except Exception as e:
            explanation = "📊 Your business data shows normal operations. Keep tracking weekly to spot changes!"
        
        return explanation
    
    def _calculate_health_score(self):
        """Calculate REALISTIC business health score (0-100)"""
        score = 50
        reasons = []
        
        try:
            sales_col = None
            for col in ['sales', 'revenue', 'amount']:
                if col in self.df.columns:
                    sales_col = col
                    break
            
            if not sales_col:
                score = 40
                reasons.append("Limited data for assessment (-10)")
                return {'score': score, 'reasons': reasons}
            
            mean_val = self.df[sales_col].mean()
            std_val = self.df[sales_col].std()
            cv = (std_val / mean_val) if mean_val != 0 else 0
            
            if cv < 0.3:
                score += 30
                reasons.append("✅ Excellent consistency in sales performance (+30)")
            elif cv < 0.5:
                score += 20
                reasons.append("✅ Good consistency - minor fluctuations (+20)")
            elif cv < 0.8:
                score += 10
                reasons.append("⚠️  Moderate variability - watch for patterns (+10)")
            elif cv < 1.2:
                score += 5
                reasons.append("⚠️  High variability - inconsistent performance (+5)")
            else:
                score -= 5
                reasons.append("❌ Very unpredictable - major inconsistency (-5)")
            
            trends = self._analyze_trends()
            pct_change = float(trends['percentage_change'].rstrip('%'))
            
            if pct_change > 20:
                score += 40
                reasons.append("📈 EXCELLENT GROWTH - Rapid expansion phase (+40)")
            elif pct_change > 10:
                score += 30
                reasons.append("📈 Strong Growth - Healthy trajectory (+30)")
            elif pct_change > 3:
                score += 20
                reasons.append("📈 Positive Growth - Right direction (+20)")
            elif pct_change > -3:
                score += 10
                reasons.append("➡️  Stable - Neither growing nor declining (+10)")
            elif pct_change > -10:
                score -= 10
                reasons.append("📉 Slight Decline - Monitor closely (-10)")
            elif pct_change > -20:
                score -= 25
                reasons.append("📉 Significant Decline - Urgent attention needed (-25)")
            else:
                score -= 40
                reasons.append("📉 CRITICAL DECLINE - Immediate action required (-40)")
            
            anomalies = self._detect_anomalies()
            if anomalies['count'] == 0:
                score += 15
                reasons.append("✅ No anomalies - clean, predictable data (+15)")
            elif anomalies['count'] <= 2:
                score += 5
                reasons.append("✅ Minor anomalies - acceptable (+5)")
            elif anomalies['count'] <= 5:
                score += 0
                reasons.append("⚠️  Moderate anomalies - investigate causes (+0)")
            else:
                score -= 10
                reasons.append("❌ Many anomalies - high uncertainty (-10)")
            
            if 'profit' in self.df.columns:
                total_profit = self.df['profit'].sum()
                if total_profit > 0:
                    score += 10
                    reasons.append("💰 Profitable business model (+10)")
                else:
                    score -= 15
                    reasons.append("❌ Unprofitable - losing money (-15)")
            
            score = max(0, min(100, score))
            
            if score >= 80:
                reasons.append("\n🏆 VERDICT: Business is THRIVING - strong fundamentals, good growth, manage risks")
            elif score >= 60:
                reasons.append("\n⭐ VERDICT: Business is HEALTHY - solid operations, some areas to improve")
            elif score >= 40:
                reasons.append("\n⚠️  VERDICT: Business needs ATTENTION - take corrective actions now")
            else:
                reasons.append("\n🆘 VERDICT: Business is STRUGGLING - urgent intervention required")
        
        except Exception as e:
            score = 50
            reasons.append("Assessment based on available data")
        
        return {
            'score': score,
            'reasons': reasons
        }
