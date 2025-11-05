        
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from config import Config, CITY_COORDINATES

class IntegratedAnalysis:
    def __init__(self, pollution_data, court_data):
        self.pollution_data = pollution_data
        self.court_data = court_data
        self.config = Config()
        self.setup_plotting()
        self.merged_data = None
    
    def setup_plotting(self):
        """Setup plotting style"""
        plt.style.use(self.config.PLOT_STYLE)
        sns.set_palette(self.config.COLOR_PALETTE)
    
    def integrate_datasets(self):
        """Integrate pollution and court datasets"""
        print("=== INTEGRATING DATASETS ===")
        
        # Create city-court mapping
        city_court_mapping = {
            'Delhi': 'Delhi High Court',
            'Mumbai': 'Bombay High Court', 
            'Chennai': 'Madras High Court',
            'Kolkata': 'Kolkata High Court',
            'Bengaluru': 'Karnataka High Court',
            'Hyderabad': 'Telangana High Court',
            'Ahmedabad': 'Gujarat High Court',
            'Pune': 'Bombay High Court',
            'Jaipur': 'Rajasthan High Court',
            'Lucknow': 'Allahabad High Court'
        }
        
        # Aggregate pollution data by city
        city_pollution = self.pollution_data.groupby('city').agg({
            'pm2_5': 'mean',
            'pm10': 'mean', 
            'no2': 'mean',
            'income_level': lambda x: (x == 'Low').mean(),  # Percentage of low-income areas
            'population_density': 'mean'
        }).reset_index()
        
        city_pollution.rename(columns={'income_level': 'low_income_ratio'}, inplace=True)
        city_pollution['court'] = city_pollution['city'].map(city_court_mapping)
        
        # Aggregate court data by court
        court_metrics = self.court_data.groupby('court').agg({
            'case_id': 'count',
            'judgment': lambda x: (x == 'Allowed').mean(),
            'environmental_impact_score': 'mean',
            'case_duration_days': 'mean',
            'case_type': lambda x: (x == 'Air Pollution').mean()  # Percentage of air pollution cases
        }).reset_index()
        
        court_metrics.rename(columns={
            'case_id': 'total_cases',
            'judgment': 'success_rate',
            'case_type': 'air_pollution_case_ratio'
        }, inplace=True)
        
        # Merge datasets
        self.merged_data = pd.merge(city_pollution, court_metrics, on='court', how='inner')
        
        print(f"Merged dataset shape: {self.merged_data.shape}")
        print("Cities in merged data:", self.merged_data['city'].tolist())
        
        return self.merged_data
    
    def analyze_relationships(self):
        """Analyze relationships between pollution and court metrics"""
        if self.merged_data is None:
            self.integrate_datasets()
        
        print("=== INTEGRATED ANALYSIS ===")
        
        # Create comprehensive visualization
        self._create_integrated_visualizations()
        
        # Statistical analysis
        self._perform_statistical_analysis()
    
    def _create_integrated_visualizations(self):
        """Create integrated visualizations"""
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        
        # 1. Pollution vs Court activity
        axes[0, 0].scatter(self.merged_data['pm2_5'], self.merged_data['total_cases'], alpha=0.7, s=100)
        for i, row in self.merged_data.iterrows():
            axes[0, 0].annotate(row['city'], (row['pm2_5'], row['total_cases']), 
                               xytext=(5, 5), textcoords='offset points', alpha=0.8)
        axes[0, 0].set_xlabel('Average PM2.5 (μg/m³)')
        axes[0, 0].set_ylabel('Number of Environmental Cases')
        axes[0, 0].set_title('Pollution Levels vs Environmental Litigation')
        axes[0, 0].grid(True, alpha=0.3)
        
        # 2. Environmental justice: Income vs Pollution
        axes[0, 1].scatter(self.merged_data['low_income_ratio'], self.merged_data['pm2_5'], alpha=0.7, s=100)
        for i, row in self.merged_data.iterrows():
            axes[0, 1].annotate(row['city'], (row['low_income_ratio'], row['pm2_5']), 
                               xytext=(5, 5), textcoords='offset points', alpha=0.8)
        axes[0, 1].set_xlabel('Proportion of Low-Income Areas')
        axes[0, 1].set_ylabel('Average PM2.5 (μg/m³)')
        axes[0, 1].set_title('Environmental Justice: Income vs Pollution')
        axes[0, 1].grid(True, alpha=0.3)
        
        # 3. Judicial effectiveness vs Pollution
        axes[0, 2].scatter(self.merged_data['success_rate'] * 100, self.merged_data['pm2_5'], alpha=0.7, s=100)
        for i, row in self.merged_data.iterrows():
            axes[0, 2].annotate(row['city'], (row['success_rate'] * 100, row['pm2_5']), 
                               xytext=(5, 5), textcoords='offset points', alpha=0.8)
        axes[0, 2].set_xlabel('Court Success Rate (%)')
        axes[0, 2].set_ylabel('Average PM2.5 (μg/m³)')
        axes[0, 2].set_title('Judicial Effectiveness vs Pollution Levels')
        axes[0, 2].grid(True, alpha=0.3)
        
        # 4. Correlation heatmap
        correlation_data = self.merged_data[['pm2_5', 'pm10', 'no2', 'low_income_ratio', 
                                           'total_cases', 'success_rate', 'environmental_impact_score',
                                           'air_pollution_case_ratio']]
        sns.heatmap(correlation_data.corr(), annot=True, cmap='coolwarm', center=0, ax=axes[1, 0])
        axes[1, 0].set_title('Correlation Matrix: Pollution & Court Metrics')
        
        # 5. Environmental impact vs pollution
        axes[1, 1].scatter(self.merged_data['environmental_impact_score'], self.merged_data['pm2_5'], alpha=0.7, s=100)
        for i, row in self.merged_data.iterrows():
            axes[1, 1].annotate(row['city'], (row['environmental_impact_score'], row['pm2_5']), 
                               xytext=(5, 5), textcoords='offset points', alpha=0.8)
        axes[1, 1].set_xlabel('Average Environmental Impact Score')
        axes[1, 1].set_ylabel('Average PM2.5 (μg/m³)')
        axes[1, 1].set_title('Case Impact vs Actual Pollution')
        axes[1, 1].grid(True, alpha=0.3)
        
        # 6. Case duration vs pollution
        axes[1, 2].scatter(self.merged_data['case_duration_days'], self.merged_data['pm2_5'], alpha=0.7, s=100)
        for i, row in self.merged_data.iterrows():
            axes[1, 2].annotate(row['city'], (row['case_duration_days'], row['pm2_5']), 
                               xytext=(5, 5), textcoords='offset points', alpha=0.8)
        axes[1, 2].set_xlabel('Average Case Duration (Days)')
        axes[1, 2].set_ylabel('Average PM2.5 (μg/m³)')
        axes[1, 2].set_title('Judicial Efficiency vs Pollution')
        axes[1, 2].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def _perform_statistical_analysis(self):
        """Perform statistical analysis on integrated data"""
        print("\n=== STATISTICAL ANALYSIS ===")
        
        # Correlation analysis
        pollution_case_corr = self.merged_data['pm2_5'].corr(self.merged_data['total_cases'])
        income_pollution_corr = self.merged_data['low_income_ratio'].corr(self.merged_data['pm2_5'])
        success_pollution_corr = self.merged_data['success_rate'].corr(self.merged_data['pm2_5'])
        impact_pollution_corr = self.merged_data['environmental_impact_score'].corr(self.merged_data['pm2_5'])
        
        print(f"Correlation between pollution levels and number of cases: {pollution_case_corr:.3f}")
        print(f"Correlation between low-income ratio and pollution: {income_pollution_corr:.3f}")
        print(f"Correlation between court success rate and pollution: {success_pollution_corr:.3f}")
        print(f"Correlation between environmental impact score and pollution: {impact_pollution_corr:.3f}")
        
        # Regression analysis
        self._perform_regression_analysis()
    
    def _perform_regression_analysis(self):
        """Perform simple regression analysis"""
        from sklearn.linear_model import LinearRegression
        
        # Predict pollution from court activity
        X = self.merged_data[['total_cases', 'success_rate', 'environmental_impact_score']]
        y = self.merged_data['pm2_5']
        
        model = LinearRegression()
        model.fit(X, y)
        r_squared = model.score(X, y)
        
        print(f"\nRegression Analysis - Predicting PM2.5 from Court Metrics:")
        print(f"R-squared: {r_squared:.3f}")
        print("Coefficients:")
        for feature, coef in zip(X.columns, model.coef_):
            print(f"  {feature}: {coef:.3f}")
        
        # Predict court activity from pollution
        X2 = self.merged_data[['pm2_5', 'low_income_ratio', 'population_density']]
        y2 = self.merged_data['total_cases']
        
        model2 = LinearRegression()
        model2.fit(X2, y2)
        r_squared2 = model2.score(X2, y2)
        
        print(f"\nRegression Analysis - Predicting Court Cases from Pollution:")
        print(f"R-squared: {r_squared2:.3f}")
        print("Coefficients:")
        for feature, coef in zip(X2.columns, model2.coef_):
            print(f"  {feature}: {coef:.3f}")

    def generate_insights(self):
        """Generate key insights from integrated analysis"""
        if self.merged_data is None:
            self.integrate_datasets()
        
        print("\n" + "="*60)
        print("KEY INSIGHTS FROM INTEGRATED ANALYSIS")
        print("="*60)
        
        # Calculate key metrics
        low_income_pollution = self.pollution_data[
            self.pollution_data['income_level'] == 'Low'
        ]['pm2_5'].mean()
        
        high_income_pollution = self.pollution_data[
            self.pollution_data['income_level'] == 'High'
        ]['pm2_5'].mean()
        
        disparity_ratio = low_income_pollution / high_income_pollution
        
        ngo_success_rate = (self.court_data[
            self.court_data['petitioner_type'] == 'NGO'
        ]['judgment'] == 'Allowed').mean() * 100
        
        overall_success_rate = (self.court_data['judgment'] == 'Allowed').mean() * 100
        
        # Most polluted city
        most_polluted_city = self.merged_data.loc[
            self.merged_data['pm2_5'].idxmax()
        ]['city']
        
        most_polluted_pm25 = self.merged_data['pm2_5'].max()
        
        # Most active court
        most_active_court = self.merged_data.loc[
            self.merged_data['total_cases'].idxmax()
        ]['court']
        
        most_cases = self.merged_data['total_cases'].max()
        
        print("\nENVIRONMENTAL JUSTICE INSIGHTS:")
        print(f"• Pollution Disparity: Low-income areas experience {disparity_ratio:.1f}x higher PM2.5 levels")
        print(f"• Environmental Burden: {disparity_ratio:.1f}x pollution burden on disadvantaged communities")
        print(f"• Most Polluted City: {most_polluted_city} (PM2.5: {most_polluted_pm25:.1f} μg/m³)")
        
        print("\nJUDICIAL EFFECTIVENESS INSIGHTS:")
        print(f"• NGO Success Rate: {ngo_success_rate:.1f}% vs Overall: {overall_success_rate:.1f}%")
        print(f"• Most Active Court: {most_active_court} ({most_cases} environmental cases)")
        print(f"• Average Case Duration: {self.merged_data['case_duration_days'].mean():.1f} days")
        
        print("\nINTEGRATED CORRELATIONS:")
        pollution_case_corr = self.merged_data['pm2_5'].corr(self.merged_data['total_cases'])
        income_pollution_corr = self.merged_data['low_income_ratio'].corr(self.merged_data['pm2_5'])
        
        print(f"• Pollution-Litigation Correlation: {pollution_case_corr:.3f}")
        print(f"• Income-Pollution Correlation: {income_pollution_corr:.3f}")
        
        # Policy implications
        print("\nPOLICY IMPLICATIONS:")
        if disparity_ratio > 1.5:
            print("• URGENT: Significant environmental injustice detected")
            print("• Implement targeted pollution control in low-income areas")
        else:
            print("• Moderate environmental disparity observed")
            print("• Continue monitoring and preventive measures")
        
        if pollution_case_corr > 0.5:
            print("• Strong link between pollution and environmental litigation")
            print("• Strengthen judicial capacity for environmental cases")
        else:
            print("• Weak correlation suggests under-reporting of pollution cases")
            print("• Enhance public awareness and legal aid")

    def save_results(self, filename="integrated_analysis_results.csv"):
        """Save integrated analysis results"""
        if self.merged_data is None:
            self.integrate_datasets()
        
        # Create results summary
        results_summary = {
            'total_cities_analyzed': len(self.merged_data),
            'avg_pm2_5': self.merged_data['pm2_5'].mean(),
            'avg_court_cases': self.merged_data['total_cases'].mean(),
            'pollution_disparity_ratio': self.merged_data[
                self.merged_data['low_income_ratio'] > 0.5
            ]['pm2_5'].mean() / self.merged_data[
                self.merged_data['low_income_ratio'] < 0.3
            ]['pm2_5'].mean(),
            'court_success_rate': self.merged_data['success_rate'].mean() * 100,
            'correlation_pollution_cases': self.merged_data['pm2_5'].corr(self.merged_data['total_cases'])
        }
        
        # Save detailed data
        self.merged_data.to_csv(filename, index=False)
        
        # Save summary
        summary_df = pd.DataFrame([results_summary])
        summary_filename = filename.replace('.csv', '_summary.csv')
        summary_df.to_csv(summary_filename, index=False)
        
        print(f"\nResults saved to {filename}")
        print(f"Summary saved to {summary_filename}")
        
        return self.merged_data

# Example usage
if __name__ == "__main__":
    from data_loader import DataLoader
    
    # Load data
    loader = DataLoader()
    pollution_data = loader.load_air_quality_data(5000)
    court_data = loader.load_court_cases_data(300)
    
    # Perform integrated analysis
    analyzer = IntegratedAnalysis(pollution_data, court_data)
    merged_data = analyzer.integrate_datasets()
    analyzer.analyze_relationships()
    analyzer.generate_insights()
    analyzer.save_results()