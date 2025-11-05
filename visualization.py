import plotly.express as px
import plotly.graph_objects as go
import folium
from folium import plugins
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from config import Config

class AdvancedVisualization:
    def __init__(self):
        self.config = Config()
        self.setup_plotting()
    
    def setup_plotting(self):
        """Setup plotting style"""
        plt.style.use(self.config.PLOT_STYLE)
        sns.set_palette(self.config.COLOR_PALETTE)
    
    def create_interactive_pollution_map(self, pollution_data):
        """Create interactive pollution map"""
        print("Creating interactive pollution map...")
        
        # Aggregate data by city
        city_agg = pollution_data.groupby('city').agg({
            'pm2_5': 'mean',
            'pm10': 'mean',
            'no2': 'mean',
            'latitude': 'first',
            'longitude': 'first',
            'income_level': lambda x: (x == 'Low').mean()
        }).reset_index()
        
        # Create interactive map
        fig = px.scatter_mapbox(city_agg,
                               lat="latitude",
                               lon="longitude",
                               color="pm2_5",
                               size="pm2_5",
                               color_continuous_scale="Viridis",
                               size_max=15,
                               zoom=4,
                               mapbox_style="carto-positron",
                               hover_data=['city', 'pm2_5', 'pm10', 'no2'],
                               title="Air Pollution Levels Across Indian Cities")
        
        return fig
    
    def create_pollution_timeseries(self, pollution_data):
        """Create pollution time series visualization"""
        # Resample by month
        pollution_data['date'] = pd.to_datetime(pollution_data['date'])
        monthly_data = pollution_data.set_index('date').resample('M').agg({
            'pm2_5': 'mean',
            'pm10': 'mean',
            'no2': 'mean'
        }).reset_index()
        
        fig = go.Figure()
        
        # Add traces for each pollutant
        fig.add_trace(go.Scatter(x=monthly_data['date'], y=monthly_data['pm2_5'],
                                mode='lines+markers', name='PM2.5',
                                line=dict(color='red', width=2)))
        
        fig.add_trace(go.Scatter(x=monthly_data['date'], y=monthly_data['pm10'],
                                mode='lines+markers', name='PM10',
                                line=dict(color='blue', width=2)))
        
        fig.add_trace(go.Scatter(x=monthly_data['date'], y=monthly_data['no2'],
                                mode='lines+markers', name='NO2',
                                line=dict(color='green', width=2)))
        
        fig.update_layout(title='Pollution Trends Over Time',
                         xaxis_title='Date',
                         yaxis_title='Concentration (μg/m³)',
                         hovermode='x unified')
        
        return fig
    
    def create_court_cases_sunburst(self, court_data):
        """Create sunburst chart for court cases"""
        # Prepare data for sunburst
        case_hierarchy = court_data.groupby(['court', 'case_type', 'judgment']).size().reset_index(name='count')
        
        fig = px.sunburst(case_hierarchy,
                         path=['court', 'case_type', 'judgment'],
                         values='count',
                         title='Environmental Court Cases Hierarchy',
                         color='count',
                         color_continuous_scale='Blues')
        
        return fig
    
    def create_environmental_justice_dashboard(self, pollution_data):
        """Create environmental justice dashboard"""
        # Calculate disparity metrics
        income_pollution = pollution_data.groupby('income_level').agg({
            'pm2_5': ['mean', 'std', 'count']
        }).round(2)
        
        # Create subplots
        fig = go.Figure()
        
        # Box plot for each income level
        for income_level in pollution_data['income_level'].unique():
            data = pollution_data[pollution_data['income_level'] == income_level]['pm2_5']
            fig.add_trace(go.Box(y=data, name=income_level, boxpoints='outliers'))
        
        fig.update_layout(title='Pollution Distribution by Income Level',
                         yaxis_title='PM2.5 (μg/m³)',
                         xaxis_title='Income Level')
        
        return fig
    
    def create_geographic_heatmap(self, pollution_data):
        """Create geographic heatmap using Folium"""
        # Calculate average pollution by coordinates
        heat_data = []
        for _, row in pollution_data.iterrows():
            heat_data.append([row['latitude'], row['longitude'], row['pm2_5']])
        
        # Create base map
        m = folium.Map(location=[20.5937, 78.9629], zoom_start=5)
        
        # Add heatmap
        plugins.HeatMap(heat_data, min_opacity=0.2, max_zoom=10, 
                       radius=15, blur=10, gradient={'0.4': 'blue', '0.65': 'lime', '1': 'red'}).add_to(m)
        
        # Add city markers
        city_avg = pollution_data.groupby('city').agg({
            'pm2_5': 'mean',
            'latitude': 'first',
            'longitude': 'first'
        }).reset_index()
        
        for _, row in city_avg.iterrows():
            folium.CircleMarker(
                location=[row['latitude'], row['longitude']],
                radius=row['pm2_5']/10,
                popup=f"{row['city']}<br>PM2.5: {row['pm2_5']:.1f} μg/m³",
                color='crimson',
                fill=True
            ).add_to(m)
        
        return m
    
    def create_comparative_analysis(self, integrated_data):
        """Create comparative analysis visualization"""
        fig = go.Figure()
        
        # Add bars for pollution
        fig.add_trace(go.Bar(name='PM2.5', x=integrated_data['city'], 
                            y=integrated_data['pm2_5'],
                            marker_color='lightcoral'))
        
        # Add bars for court cases
        fig.add_trace(go.Bar(name='Court Cases', x=integrated_data['city'],
                            y=integrated_data['total_cases'],
                            marker_color='lightblue'))
        
        fig.update_layout(title='Pollution Levels vs Environmental Court Cases by City',
                         xaxis_title='City',
                         yaxis_title='Values',
                         barmode='group')
        
        return fig
    
    def create_correlation_network(self, integrated_data):
        """Create correlation network visualization"""
        # Calculate correlations
        corr_matrix = integrated_data[['pm2_5', 'total_cases', 'success_rate', 
                                     'low_income_ratio', 'environmental_impact_score']].corr()
        
        # Create network graph
        fig = plt.figure(figsize=(10, 8))
        sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0,
                   square=True, linewidths=0.5)
        plt.title('Correlation Network: Pollution and Judicial Metrics')
        plt.tight_layout()
        
        return fig
    
    def save_all_visualizations(self, pollution_data, court_data, integrated_data):
        """Generate and save all visualizations"""
        print("Generating all visualizations...")
        
        # 1. Pollution map
        pollution_map = self.create_interactive_pollution_map(pollution_data)
        pollution_map.write_html("output/pollution_map.html")
        
        # 2. Time series
        timeseries = self.create_pollution_timeseries(pollution_data)
        timeseries.write_html("output/pollution_timeseries.html")
        
        # 3. Court cases sunburst
        sunburst = self.create_court_cases_sunburst(court_data)
        sunburst.write_html("output/court_cases_sunburst.html")
        
        # 4. Environmental justice
        justice_viz = self.create_environmental_justice_dashboard(pollution_data)
        justice_viz.write_html("output/environmental_justice.html")
        
        # 5. Heatmap
        heatmap = self.create_geographic_heatmap(pollution_data)
        heatmap.save("output/pollution_heatmap.html")
        
        # 6. Comparative analysis
        comparative = self.create_comparative_analysis(integrated_data)
        comparative.write_html("output/comparative_analysis.html")
        
        print("All visualizations saved to output/ directory")

# Example usage
if __name__ == "__main__":
    from data_loader import DataLoader
    from integrated_analysis import IntegratedAnalysis
    
    # Load and prepare data
    loader = DataLoader()
    pollution_data = loader.load_air_quality_data(5000)
    court_data = loader.load_court_cases_data(300)
    
    # Integrate data
    integrator = IntegratedAnalysis(pollution_data, court_data)
    integrated_data = integrator.integrate_datasets()
    
    # Create visualizations
    viz = AdvancedVisualization()
    viz.save_all_visualizations(pollution_data, court_data, integrated_data)