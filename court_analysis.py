import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from textblob import TextBlob
from wordcloud import WordCloud
from config import Config

class CourtAnalysis:
    def __init__(self, data):
        self.data = data
        self.config = Config()
        self.setup_plotting()
    
    def setup_plotting(self):
        """Setup plotting style"""
        plt.style.use(self.config.PLOT_STYLE)
        sns.set_palette(self.config.COLOR_PALETTE)
    
    def basic_statistics(self):
        """Generate basic court case statistics"""
        print("=== COURT CASES BASIC STATISTICS ===")
        print(f"Total cases: {len(self.data)}")
        print(f"Time period: {self.data['filing_year'].min()} - {self.data['filing_year'].max()}")
        print(f"Courts covered: {len(self.data['court'].unique())}")
        
        # Success rates
        overall_success = (self.data['judgment'] == 'Allowed').mean() * 100
        print(f"Overall success rate: {overall_success:.1f}%")
        
        # Case duration
        avg_duration = self.data['case_duration_days'].mean()
        print(f"Average case duration: {avg_duration:.1f} days")
    
    def create_visualizations(self):
        """Create comprehensive court case visualizations"""
        fig, axes = plt.subplots(2, 3, figsize=(20, 12))
        
        # 1. Case types distribution
        case_type_counts = self.data['case_type'].value_counts()
        axes[0, 0].pie(case_type_counts.values, labels=case_type_counts.index, autopct='%1.1f%%')
        axes[0, 0].set_title('Distribution of Case Types')
        
        # 2. Success rate by petitioner type
        success_rates = self.data.groupby('petitioner_type')['judgment'].apply(
            lambda x: (x == 'Allowed').mean() * 100
        ).sort_values(ascending=False)
        
        sns.barplot(x=success_rates.values, y=success_rates.index, ax=axes[0, 1])
        axes[0, 1].set_title('Case Success Rate by Petitioner Type')
        axes[0, 1].set_xlabel('Success Rate (%)')
        
        # 3. Cases over time
        yearly_cases = self.data.groupby('filing_year').size()
        axes[0, 2].plot(yearly_cases.index, yearly_cases.values, marker='o')
        axes[0, 2].set_title('Environmental Cases Filed per Year')
        axes[0, 2].set_xlabel('Year')
        axes[0, 2].set_ylabel('Number of Cases')
        axes[0, 2].grid(True, alpha=0.3)
        
        # 4. Case duration by court
        court_duration = self.data.groupby('court')['case_duration_days'].mean().sort_values(ascending=False)
        sns.barplot(x=court_duration.values, y=court_duration.index, ax=axes[1, 0])
        axes[1, 0].set_title('Average Case Duration by Court (Days)')
        axes[1, 0].set_xlabel('Duration (Days)')
        
        # 5. Environmental impact by case type
        impact_by_type = self.data.groupby('case_type')['environmental_impact_score'].mean().sort_values(ascending=False)
        sns.barplot(x=impact_by_type.values, y=impact_by_type.index, ax=axes[1, 1])
        axes[1, 1].set_title('Average Environmental Impact Score by Case Type')
        axes[1, 1].set_xlabel('Impact Score')
        
        # 6. Judgment distribution
        judgment_counts = self.data['judgment'].value_counts()
        axes[1, 2].pie(judgment_counts.values, labels=judgment_counts.index, autopct='%1.1f%%')
        axes[1, 2].set_title('Distribution of Judgments')
        
        plt.tight_layout()
        plt.show()
    
    def text_analysis(self):
        """Perform text analysis on case descriptions"""
        print("=== TEXT ANALYSIS OF COURT CASES ===")
        
        # Sentiment analysis
        self.data['sentiment'] = self.data['case_text'].apply(lambda x: TextBlob(x).sentiment.polarity)
        self.data['sentiment_category'] = pd.cut(self.data['sentiment'], 
                                               bins=[-1, -0.1, 0.1, 1], 
                                               labels=['Negative', 'Neutral', 'Positive'])
        
        # Create visualizations
        self._plot_text_analysis()
        
        # Success rate by sentiment
        self.data['success'] = self.data['judgment'] == 'Allowed'
        success_by_sentiment = self.data.groupby('sentiment_category')['success'].mean() * 100
        
        print("\nSuccess Rate by Sentiment Category:")
        for category, rate in success_by_sentiment.items():
            print(f"{category}: {rate:.1f}%")
    
    def _plot_text_analysis(self):
        """Plot text analysis results"""
        fig, axes = plt.subplots(1, 3, figsize=(18, 5))
        
        # 1. Sentiment by judgment
        sentiment_by_judgment = self.data.groupby('judgment')['sentiment'].mean()
        sns.barplot(x=sentiment_by_judgment.index, y=sentiment_by_judgment.values, ax=axes[0])
        axes[0].set_title('Average Sentiment by Judgment Type')
        axes[0].tick_params(axis='x', rotation=45)
        
        # 2. Word cloud for allowed cases
        allowed_text = ' '.join(self.data[self.data['judgment'] == 'Allowed']['case_text'])
        wordcloud = WordCloud(width=800, height=400, background_color='white').generate(allowed_text)
        axes[1].imshow(wordcloud, interpolation='bilinear')
        axes[1].set_title('Word Cloud - Allowed Cases')
        axes[1].axis('off')
        
        # 3. Sentiment distribution
        sns.histplot(data=self.data, x='sentiment', hue='judgment', multiple="stack", alpha=0.7, ax=axes[2])
        axes[2].set_title('Sentiment Distribution by Judgment')
        axes[2].set_xlabel('Sentiment Polarity')
        
        plt.tight_layout()
        plt.show()
    
    def temporal_analysis(self):
        """Analyze temporal trends in court cases"""
        print("=== TEMPORAL ANALYSIS ===")
        
        # Cases by year and type
        yearly_case_types = pd.crosstab(self.data['filing_year'], self.data['case_type'])
        
        plt.figure(figsize=(12, 8))
        yearly_case_types.plot(kind='line', marker='o', ax=plt.gca())
        plt.title('Environmental Cases by Type Over Time')
        plt.xlabel('Year')
        plt.ylabel('Number of Cases')
        plt.legend(title='Case Type')
        plt.grid(True, alpha=0.3)
        plt.show()
        
        # Success rate trends
        yearly_success = self.data.groupby('filing_year')['judgment'].apply(
            lambda x: (x == 'Allowed').mean() * 100
        )
        
        plt.figure(figsize=(10, 6))
        plt.plot(yearly_success.index, yearly_success.values, marker='o', linewidth=2)
        plt.title('Success Rate of Environmental Cases Over Time')
        plt.xlabel('Year')
        plt.ylabel('Success Rate (%)')
        plt.grid(True, alpha=0.3)
        plt.show()

# Example usage
if __name__ == "__main__":
    from data_loader import DataLoader
    loader = DataLoader()
    court_data = loader.load_court_cases_data(300)
    
    analyzer = CourtAnalysis(court_data)
    analyzer.basic_statistics()
    analyzer.create_visualizations()
    analyzer.text_analysis()
    analyzer.temporal_analysis()