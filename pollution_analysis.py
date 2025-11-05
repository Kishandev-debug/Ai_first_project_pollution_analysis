import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler
from scipy import stats
from config import Config

class PollutionAnalysis:
    def __init__(self, data):
        self.data = data
        self.config = Config()
        self.setup_plotting()
    
    def setup_plotting(self):
        """Setup plotting style"""
        plt.style.use(self.config.PLOT_STYLE)
        sns.set_palette(self.config.COLOR_PALETTE)
    
    def basic_statistics(self):
        """Generate basic statistics"""
        print("=== BASIC AIR QUALITY STATISTICS ===")
        print(self.data.describe())
        
        # Cities exceeding WHO guidelines
        cities_above_threshold = self.data.groupby('city').apply(
            lambda x: (x['pm2_5'] > self.config.PM25_THRESHOLD).mean() * 100
        ).sort_values(ascending=False)
        
        print("\n=== CITIES EXCEEDING WHO PM2.5 GUIDELINES ===")
        for city, percent in cities_above_threshold.items():
            print(f"{city}: {percent:.1f}% of readings above threshold")
    
    def create_visualizations(self):
        """Create comprehensive visualizations"""
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        
        # 1. Pollution by city
        city_pollution = self.data.groupby('city')['pm2_5'].mean().sort_values(ascending=False)
        sns.barplot(x=city_pollution.values, y=city_pollution.index, ax=axes[0, 0])
        axes[0, 0].set_title('Average PM2.5 by City')
        axes[0, 0].set_xlabel('PM2.5 (μg/m³)')
        
        # 2. Correlation heatmap
        pollution_correlation = self.data[['pm2_5', 'pm10', 'no2', 'so2', 'co', 'o3']].corr()
        sns.heatmap(pollution_correlation, annot=True, cmap='coolwarm', center=0, ax=axes[0, 1])
        axes[0, 1].set_title('Pollution Parameters Correlation')
        
        # 3. Income level analysis
        sns.boxplot(data=self.data, x='income_level', y='pm2_5', ax=axes[1, 0])
        axes[1, 0].set_title('PM2.5 Distribution by Income Level')
        axes[1, 0].set_yscale('log')
        
        # 4. Temporal analysis
        self.data['month'] = self.data['date'].dt.month
        monthly_pollution = self.data.groupby('month')['pm2_5'].mean()
        axes[1, 1].plot(monthly_pollution.index, monthly_pollution.values, marker='o')
        axes[1, 1].set_title('Monthly Average PM2.5')
        axes[1, 1].set_xlabel('Month')
        axes[1, 1].set_ylabel('PM2.5 (μg/m³)')
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def environmental_justice_analysis(self):
        """Analyze environmental justice aspects"""
        print("=== ENVIRONMENTAL JUSTICE ANALYSIS ===")
        
        # Pollution by income level
        income_pollution = self.data.groupby('income_level').agg({
            'pm2_5': ['mean', 'std', 'count'],
            'pm10': ['mean', 'std'],
            'no2': ['mean', 'std']
        }).round(2)
        
        print("Pollution Levels by Income Group:")
        print(income_pollution)
        
        # Statistical test
        low_income = self.data[self.data['income_level'] == 'Low']['pm2_5']
        high_income = self.data[self.data['income_level'] == 'High']['pm2_5']
        
        t_stat, p_value = stats.ttest_ind(low_income, high_income, equal_var=False)
        
        print(f"\nT-test for PM2.5 disparity (Low vs High income):")
        print(f"T-statistic: {t_stat:.3f}, P-value: {p_value:.3e}")
        
        # Disparity visualization
        self._plot_environmental_justice()
        
        return income_pollution
    
    def _plot_environmental_justice(self):
        """Plot environmental justice analysis"""
        fig, axes = plt.subplots(1, 3, figsize=(18, 5))
        
        # 1. Pollution metrics by income
        pollution_metrics = ['pm2_5', 'pm10', 'no2']
        income_groups = self.data['income_level'].unique()
        
        for metric in pollution_metrics:
            means = [self.data[self.data['income_level'] == group][metric].mean() for group in income_groups]
            axes[0].plot(income_groups, means, marker='o', label=metric)
        
        axes[0].set_title('Pollution Levels by Income Group')
        axes[0].set_xlabel('Income Level')
        axes[0].set_ylabel('Concentration')
        axes[0].legend()
        axes[0].set_yscale('log')
        
        # 2. Cumulative distribution
        for income_level in income_groups:
            data = self.data[self.data['income_level'] == income_level]['pm2_5']
            axes[1].hist(data, bins=50, alpha=0.6, label=income_level, density=True)
        
        axes[1].set_xlabel('PM2.5 (μg/m³)')
        axes[1].set_ylabel('Density')
        axes[1].set_title('PM2.5 Distribution by Income')
        axes[1].legend()
        
        # 3. Disparity ratio
        base_level = self.data[self.data['income_level'] == 'High']['pm2_5'].mean()
        disparity_ratios = []
        for income_level in income_groups:
            ratio = self.data[self.data['income_level'] == income_level]['pm2_5'].mean() / base_level
            disparity_ratios.append(ratio)
        
        axes[2].bar(income_groups, disparity_ratios, color=['red', 'orange', 'green'])
        axes[2].axhline(y=1, color='black', linestyle='--', alpha=0.5)
        axes[2].set_title('Pollution Disparity Ratio\n(Relative to High Income)')
        axes[2].set_ylabel('Ratio')
        
        plt.tight_layout()
        plt.show()
    
    def spatial_analysis(self):
        """Perform spatial analysis"""
        print("=== SPATIAL ANALYSIS ===")
        
        # Interactive map
        fig = px.scatter_mapbox(self.data, 
                               lat="latitude", 
                               lon="longitude", 
                               color="pm2_5",
                               size="pm2_5",
                               color_continuous_scale="Viridis",
                               range_color=(0, self.data['pm2_5'].quantile(0.95)),
                               mapbox_style="carto-positron",
                               zoom=4,
                               title="PM2.5 Concentration Across India",
                               hover_data=['city', 'income_level'])
        fig.show()
        
        # Hotspot detection
        self._detect_pollution_hotspots()
    
    def _detect_pollution_hotspots(self):
        """Detect pollution hotspots using DBSCAN"""
        coords = self.data[['latitude', 'longitude']].values
        pollution_levels = self.data[['pm2_5']].values
        
        # Scale features
        scaler = StandardScaler()
        features = scaler.fit_transform(np.column_stack([coords, pollution_levels]))
        
        # DBSCAN clustering
        dbscan = DBSCAN(eps=0.5, min_samples=10)
        clusters = dbscan.fit_predict(features)
        
        self.data['cluster'] = clusters
        hotspot_df = self.data[self.data['cluster'] != -1]
        
        print(f"Number of pollution hotspots detected: {len(hotspot_df['cluster'].unique())}")
        
        # Plot hotspots
        plt.figure(figsize=(12, 8))
        scatter = plt.scatter(hotspot_df['longitude'], hotspot_df['latitude'], 
                             c=hotspot_df['pm2_5'], cmap='Reds', alpha=0.6)
        plt.colorbar(scatter, label='PM2.5 (μg/m³)')
        plt.xlabel('Longitude')
        plt.ylabel('Latitude')
        plt.title('Pollution Hotspots in India')
        plt.grid(True, alpha=0.3)
        plt.show()

# Example usage
if __name__ == "__main__":
    from data_loader import DataLoader
    loader = DataLoader()
    air_data = loader.load_air_quality_data(5000)
    
    analyzer = PollutionAnalysis(air_data)
    analyzer.basic_statistics()
    analyzer.create_visualizations()
    analyzer.environmental_justice_analysis()
    analyzer.spatial_analysis()