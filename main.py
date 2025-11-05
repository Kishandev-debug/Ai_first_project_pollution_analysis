"""
Main execution file for Environmental Justice Analysis Project
NTCC Project: AI for mapping pollution exposure disparities & Analysis environmental court rulings
"""

import warnings
warnings.filterwarnings('ignore')

from data_loader import DataLoader
from pollution_analysis import PollutionAnalysis
from court_analysis import CourtAnalysis
from integrated_analysis import IntegratedAnalysis
from predictive_models import PredictiveModels
from visualization import AdvancedVisualization

def main():
    """Main execution function"""
    print("="*70)
    print("🌍 AI FOR ENVIRONMENTAL JUSTICE ANALYSIS")
    print("NTCC Project: Pollution Exposure & Environmental Court Analysis")
    print("="*70)
    
    # Initialize data loader
    print("\n📊 Loading data...")
    loader = DataLoader()
    
    # Load datasets
    pollution_data = loader.load_air_quality_data(10000)
    court_data = loader.load_court_cases_data(500)
    
    print(f"✅ Air quality data loaded: {len(pollution_data)} records")
    print(f"✅ Court cases data loaded: {len(court_data)} cases")
    
    # 1. Pollution Analysis
    print("\n" + "="*50)
    print("🌫️ POLLUTION ANALYSIS")
    print("="*50)
    
    pollution_analyzer = PollutionAnalysis(pollution_data)
    pollution_analyzer.basic_statistics()
    pollution_analyzer.create_visualizations()
    income_pollution = pollution_analyzer.environmental_justice_analysis()
    pollution_analyzer.spatial_analysis()
    
    # 2. Court Cases Analysis
    print("\n" + "="*50)
    print("⚖️ COURT CASES ANALYSIS")
    print("="*50)
    
    court_analyzer = CourtAnalysis(court_data)
    court_analyzer.basic_statistics()
    court_analyzer.create_visualizations()
    court_analyzer.text_analysis()
    court_analyzer.temporal_analysis()
    
    # 3. Integrated Analysis
    print("\n" + "="*50)
    print("🔗 INTEGRATED ANALYSIS")
    print("="*50)
    
    integrated_analyzer = IntegratedAnalysis(pollution_data, court_data)
    merged_data = integrated_analyzer.integrate_datasets()
    integrated_analyzer.analyze_relationships()
    integrated_analyzer.generate_insights()
    integrated_analyzer.save_results()
    
    # 4. Predictive Modeling
    print("\n" + "="*50)
    print("🤖 PREDICTIVE MODELING")
    print("="*50)
    
    predictor = PredictiveModels(pollution_data, court_data)
    model_results = predictor.run_all_models()
    
    # 5. Advanced Visualizations
    print("\n" + "="*50)
    print("📊 ADVANCED VISUALIZATIONS")
    print("="*50)
    
    visualizer = AdvancedVisualization()
    visualizer.save_all_visualizations(pollution_data, court_data, merged_data)
    
    print("\n" + "="*70)
    print("🎉 ANALYSIS COMPLETED SUCCESSFULLY!")
    print("="*70)
    print("\n📁 Output files saved in 'output/' directory")
    print("🌐 Run 'streamlit run app.py' for interactive dashboard")
    print("📊 Check generated HTML files for interactive visualizations")

def run_individual_module():
    """Run individual analysis modules"""
    print("\nSelect analysis module to run:")
    print("1. Pollution Analysis")
    print("2. Court Cases Analysis") 
    print("3. Integrated Analysis")
    print("4. Predictive Models")
    print("5. All Modules (Complete Analysis)")
    print("6. Interactive Dashboard")
    
    choice = input("\nEnter your choice (1-6): ")
    
    loader = DataLoader()
    pollution_data = loader.load_air_quality_data(5000)
    court_data = loader.load_court_cases_data(300)
    
    if choice == "1":
        analyzer = PollutionAnalysis(pollution_data)
        analyzer.basic_statistics()
        analyzer.create_visualizations()
        
    elif choice == "2":
        analyzer = CourtAnalysis(court_data)
        analyzer.basic_statistics()
        analyzer.create_visualizations()
        
    elif choice == "3":
        analyzer = IntegratedAnalysis(pollution_data, court_data)
        analyzer.integrate_datasets()
        analyzer.analyze_relationships()
        
    elif choice == "4":
        predictor = PredictiveModels(pollution_data, court_data)
        predictor.run_all_models()
        
    elif choice == "5":
        main()
        
    elif choice == "6":
        print("Starting Streamlit dashboard...")
        print("Run: streamlit run app.py")
        
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    print("Environmental Justice Analysis System")
    print("1. Run complete analysis")
    print("2. Run individual module")
    
    option = input("Select option (1 or 2): ")
    
    if option == "1":
        main()
    elif option == "2":
        run_individual_module()
    else:
        print("Starting complete analysis...")
        main()