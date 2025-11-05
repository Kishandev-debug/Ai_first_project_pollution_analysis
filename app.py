# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns
# import plotly.express as px
# import plotly.graph_objects as go
# from data_loader import DataLoader
# from config import Config

# # Set page configuration
# st.set_page_config(
#     page_title="AI for Environmental Justice",
#     page_icon="🌍",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Custom CSS
# st.markdown("""
# <style>
#     .main-header {
#         font-size: 3rem;
#         color: #1f77b4;
#         text-align: center;
#         margin-bottom: 2rem;
#     }
#     .section-header {
#         font-size: 2rem;
#         color: #2e86ab;
#         margin-top: 2rem;
#         margin-bottom: 1rem;
#     }
#     .metric-card {
#         background-color: #f0f2f6;
#         padding: 1rem;
#         border-radius: 0.5rem;
#         border-left: 4px solid #1f77b4;
#         margin: 0.5rem 0;
#     }
#     .insight-box {
#         background-color: #e8f4fd;
#         padding: 1rem;
#         border-radius: 0.5rem;
#         border-left: 4px solid #ff6b6b;
#         margin: 0.5rem 0;
#     }
#     .recommendation-box {
#         background-color: #f0f8f0;
#         padding: 1rem;
#         border-radius: 0.5rem;
#         border-left: 4px solid #28a745;
#         margin: 0.5rem 0;
#     }
# </style>
# """, unsafe_allow_html=True)

# class EnvironmentalJusticeApp:
#     def __init__(self):
#         self.config = Config()
#         self.loader = DataLoader()
#         self.pollution_data = None
#         self.court_data = None
        
#     def load_data(self):
#         """Load sample data"""
#         pollution_data = self.loader.load_air_quality_data(5000)
#         court_data = self.loader.load_court_cases_data(300)
#         return pollution_data, court_data
        
#     def run(self):
#         """Main application"""
#         # Header
#         st.markdown('<h1 class="main-header">🌍 AI for Environmental Justice</h1>', unsafe_allow_html=True)
#         st.markdown("### Mapping Pollution Exposure Disparities & Analyzing Environmental Court Rulings")
        
#         # Sidebar
#         st.sidebar.title("Navigation")
#         app_mode = st.sidebar.selectbox(
#             "Choose Analysis Module",
#             ["Overview", "Pollution Analysis", "Court Cases Analysis", 
#              "Integrated Analysis", "Predictive Models", "Visualizations", "Recommendations"]
#         )
        
#         # Load data
#         if self.pollution_data is None or self.court_data is None:
#             with st.spinner('Loading data...'):
#                 self.pollution_data, self.court_data = self.load_data()
        
#         # Route to appropriate module
#         if app_mode == "Overview":
#             self.show_overview()
#         elif app_mode == "Pollution Analysis":
#             self.show_pollution_analysis()
#         elif app_mode == "Court Cases Analysis":
#             self.show_court_analysis()
#         elif app_mode == "Integrated Analysis":
#             self.show_integrated_analysis()
#         elif app_mode == "Predictive Models":
#             self.show_predictive_models()
#         elif app_mode == "Visualizations":
#             self.show_visualizations()
#         elif app_mode == "Recommendations":
#             self.show_recommendations()
    
#     def show_overview(self):
#         """Show project overview"""
#         st.markdown('<h2 class="section-header">📊 Project Overview</h2>', unsafe_allow_html=True)
        
#         col1, col2 = st.columns(2)
        
#         with col1:
#             st.subheader("🌫️ Air Quality Data")
#             st.write(f"**Total Records:** {len(self.pollution_data):,}")
#             st.write(f"**Cities Covered:** {len(self.pollution_data['city'].unique())}")
#             st.write(f"**Time Period:** {self.pollution_data['date'].min().date()} to {self.pollution_data['date'].max().date()}")
            
#             # Key pollution metrics
#             avg_pm25 = self.pollution_data['pm2_5'].mean()
#             max_pm25 = self.pollution_data['pm2_5'].max()
#             st.metric("Average PM2.5", f"{avg_pm25:.1f} μg/m³")
#             st.metric("Maximum PM2.5", f"{max_pm25:.1f} μg/m³")
            
#             # Cities list
#             st.subheader("Cities Analyzed")
#             cities = list(self.pollution_data['city'].unique())
#             st.write(", ".join(cities))
            
#         with col2:
#             st.subheader("⚖️ Court Cases Data")
#             st.write(f"**Total Cases:** {len(self.court_data):,}")
#             st.write(f"**Courts Covered:** {len(self.court_data['court'].unique())}")
#             st.write(f"**Case Types:** {len(self.court_data['case_type'].unique())}")
            
#             # Key court metrics
#             success_rate = (self.court_data['judgment'] == 'Allowed').mean() * 100
#             avg_duration = self.court_data['case_duration_days'].mean()
#             st.metric("Case Success Rate", f"{success_rate:.1f}%")
#             st.metric("Average Case Duration", f"{avg_duration:.1f} days")
            
#             # Courts list
#             st.subheader("Courts Analyzed")
#             courts = list(self.court_data['court'].unique())
#             for court in courts:
#                 st.write(f"• {court}")
        
#         # Quick insights
#         st.markdown("---")
#         st.subheader("🚨 Key Insights at a Glance")
        
#         col1, col2, col3, col4 = st.columns(4)
        
#         with col1:
#             # Pollution disparity
#             low_income_pm25 = self.pollution_data[self.pollution_data['income_level'] == 'Low']['pm2_5'].mean()
#             high_income_pm25 = self.pollution_data[self.pollution_data['income_level'] == 'High']['pm2_5'].mean()
#             disparity_ratio = low_income_pm25 / high_income_pm25
            
#             st.metric("Pollution Disparity Ratio", f"{disparity_ratio:.1f}x", 
#                      help="Low-income areas experience this many times higher pollution")
        
#         with col2:
#             # NGO effectiveness
#             ngo_success = (self.court_data[self.court_data['petitioner_type'] == 'NGO']['judgment'] == 'Allowed').mean() * 100
#             overall_success = (self.court_data['judgment'] == 'Allowed').mean() * 100
#             ngo_advantage = ngo_success - overall_success
            
#             st.metric("NGO Success Advantage", f"+{ngo_advantage:.1f}%",
#                      help="NGOs have higher success rate than overall average")
        
#         with col3:
#             # Most common case type
#             common_case = self.court_data['case_type'].value_counts().index[0]
#             common_count = self.court_data['case_type'].value_counts().iloc[0]
#             st.metric("Most Common Case Type", common_case,
#                      help=f"{common_count} cases")
        
#         with col4:
#             # Most polluted city
#             city_pollution = self.pollution_data.groupby('city')['pm2_5'].mean()
#             most_polluted = city_pollution.idxmax()
#             most_polluted_value = city_pollution.max()
#             st.metric("Most Polluted City", most_polluted,
#                      help=f"PM2.5: {most_polluted_value:.1f} μg/m³")
        
#         # Data preview
#         st.markdown("---")
#         col1, col2 = st.columns(2)
        
#         with col1:
#             st.subheader("Air Quality Data Preview")
#             st.dataframe(self.pollution_data.head(10), use_container_width=True)
            
#         with col2:
#             st.subheader("Court Cases Data Preview")
#             st.dataframe(self.court_data.head(10), use_container_width=True)
    
#     def show_pollution_analysis(self):
#         """Show pollution analysis"""
#         st.markdown('<h2 class="section-header">🌫️ Pollution Analysis</h2>', unsafe_allow_html=True)
        
#         tab1, tab2, tab3, tab4 = st.tabs(["Basic Statistics", "Environmental Justice", "Spatial Analysis", "Detailed Analysis"])
        
#         with tab1:
#             st.subheader("Basic Statistics")
            
#             col1, col2 = st.columns(2)
            
#             with col1:
#                 # Summary statistics
#                 st.write("**Pollution Parameters Summary:**")
#                 summary_stats = self.pollution_data[['pm2_5', 'pm10', 'no2', 'so2', 'co', 'o3']].describe()
#                 st.dataframe(summary_stats, use_container_width=True)
            
#             with col2:
#                 # Cities exceeding thresholds
#                 st.write("**Cities Exceeding WHO PM2.5 Guidelines (25 μg/m³):**")
#                 cities_above = self.pollution_data.groupby('city').apply(
#                     lambda x: (x['pm2_5'] > self.config.PM25_THRESHOLD).mean() * 100
#                 ).sort_values(ascending=False)
                
#                 for city, percent in cities_above.items():
#                     st.write(f"**{city}:** {percent:.1f}% of readings above threshold")
            
#             # Correlation heatmap
#             st.subheader("Pollution Parameters Correlation")
#             pollution_correlation = self.pollution_data[['pm2_5', 'pm10', 'no2', 'so2', 'co', 'o3']].corr()
#             fig, ax = plt.subplots(figsize=(10, 8))
#             sns.heatmap(pollution_correlation, annot=True, cmap='coolwarm', center=0, ax=ax)
#             st.pyplot(fig)
        
#         with tab2:
#             st.subheader("Environmental Justice Analysis")
            
#             # Pollution by income level
#             income_pollution = self.pollution_data.groupby('income_level').agg({
#                 'pm2_5': ['mean', 'std', 'count'],
#                 'pm10': ['mean', 'std'],
#                 'no2': ['mean', 'std']
#             }).round(2)
            
#             st.write("**Pollution Levels by Income Group:**")
#             st.dataframe(income_pollution, use_container_width=True)
            
#             # Visualization
#             col1, col2 = st.columns(2)
            
#             with col1:
#                 # Box plot
#                 fig, ax = plt.subplots(figsize=(10, 6))
#                 sns.boxplot(data=self.pollution_data, x='income_level', y='pm2_5', ax=ax)
#                 ax.set_yscale('log')
#                 ax.set_title('PM2.5 Distribution by Income Level')
#                 ax.set_ylabel('PM2.5 (μg/m³)')
#                 st.pyplot(fig)
            
#             with col2:
#                 # Disparity ratio
#                 base_level = self.pollution_data[self.pollution_data['income_level'] == 'High']['pm2_5'].mean()
#                 income_groups = self.pollution_data['income_level'].unique()
#                 disparity_ratios = []
                
#                 for income_level in income_groups:
#                     ratio = self.pollution_data[self.pollution_data['income_level'] == income_level]['pm2_5'].mean() / base_level
#                     disparity_ratios.append(ratio)
                
#                 fig, ax = plt.subplots(figsize=(10, 6))
#                 bars = ax.bar(income_groups, disparity_ratios, color=['red', 'orange', 'green'])
#                 ax.axhline(y=1, color='black', linestyle='--', alpha=0.5)
#                 ax.set_title('Pollution Disparity Ratio\n(Relative to High Income)')
#                 ax.set_ylabel('Ratio')
                
#                 # Add value labels on bars
#                 for bar, ratio in zip(bars, disparity_ratios):
#                     ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05, 
#                            f'{ratio:.1f}x', ha='center', va='bottom')
                
#                 st.pyplot(fig)
        
#         with tab3:
#             st.subheader("Spatial Analysis")
            
#             # Interactive map
#             st.write("**Interactive Pollution Map:**")
#             city_avg = self.pollution_data.groupby('city').agg({
#                 'pm2_5': 'mean', 'latitude': 'first', 'longitude': 'first'
#             }).reset_index()
            
#             fig = px.scatter_mapbox(city_avg,
#                                    lat="latitude",
#                                    lon="longitude",
#                                    size="pm2_5",
#                                    color="pm2_5",
#                                    hover_name="city",
#                                    color_continuous_scale="Viridis",
#                                    zoom=4,
#                                    mapbox_style="carto-positron",
#                                    title="PM2.5 Concentration Across Indian Cities")
#             st.plotly_chart(fig, use_container_width=True)
            
#             # City-wise comparison
#             st.subheader("City-wise Pollution Comparison")
#             city_avg = self.pollution_data.groupby('city').agg({
#                 'pm2_5': 'mean',
#                 'pm10': 'mean',
#                 'no2': 'mean'
#             }).reset_index()
            
#             fig = go.Figure()
#             fig.add_trace(go.Bar(name='PM2.5', x=city_avg['city'], y=city_avg['pm2_5']))
#             fig.add_trace(go.Bar(name='PM10', x=city_avg['city'], y=city_avg['pm10']))
#             fig.add_trace(go.Bar(name='NO2', x=city_avg['city'], y=city_avg['no2']))
            
#             fig.update_layout(title='Average Pollution Levels by City',
#                              xaxis_title='City',
#                              yaxis_title='Concentration (μg/m³)',
#                              barmode='group')
#             st.plotly_chart(fig, use_container_width=True)
        
#         with tab4:
#             st.subheader("Detailed Pollution Analysis")
            
#             # Temporal analysis
#             st.write("**Temporal Trends:**")
#             self.pollution_data['month'] = self.pollution_data['date'].dt.month
#             monthly_pollution = self.pollution_data.groupby('month')['pm2_5'].mean()
            
#             fig, ax = plt.subplots(figsize=(12, 6))
#             ax.plot(monthly_pollution.index, monthly_pollution.values, marker='o', linewidth=2)
#             ax.set_title('Monthly Average PM2.5')
#             ax.set_xlabel('Month')
#             ax.set_ylabel('PM2.5 (μg/m³)')
#             ax.grid(True, alpha=0.3)
#             ax.set_xticks(range(1, 13))
#             st.pyplot(fig)
            
#             # Pollution by city and income
#             st.write("**Pollution by City and Income Level:**")
#             city_income_pollution = self.pollution_data.groupby(['city', 'income_level'])['pm2_5'].mean().unstack()
#             st.dataframe(city_income_pollution.style.background_gradient(cmap='Reds'), use_container_width=True)
    
#     def show_court_analysis(self):
#         """Show court cases analysis"""
#         st.markdown('<h2 class="section-header">⚖️ Court Cases Analysis</h2>', unsafe_allow_html=True)
        
#         tab1, tab2, tab3 = st.tabs(["Case Overview", "Success Analysis", "Temporal Analysis"])
        
#         with tab1:
#             st.subheader("Case Distribution Overview")
            
#             col1, col2 = st.columns(2)
            
#             with col1:
#                 # Case types distribution
#                 st.write("**Case Types Distribution:**")
#                 case_type_counts = self.court_data['case_type'].value_counts()
#                 fig = px.pie(values=case_type_counts.values, 
#                             names=case_type_counts.index,
#                             title='Distribution of Case Types')
#                 st.plotly_chart(fig, use_container_width=True)
            
#             with col2:
#                 # Judgment distribution
#                 st.write("**Judgment Distribution:**")
#                 judgment_counts = self.court_data['judgment'].value_counts()
#                 fig = px.pie(values=judgment_counts.values,
#                             names=judgment_counts.index,
#                             title='Distribution of Judgments')
#                 st.plotly_chart(fig, use_container_width=True)
            
#             # Court-wise statistics
#             st.subheader("Court-wise Statistics")
#             court_stats = self.court_data.groupby('court').agg({
#                 'case_id': 'count',
#                 'judgment': lambda x: (x == 'Allowed').mean() * 100,
#                 'case_duration_days': 'mean',
#                 'environmental_impact_score': 'mean'
#             }).round(2)
            
#             court_stats.columns = ['Total Cases', 'Success Rate %', 'Avg Duration Days', 'Avg Impact Score']
#             st.dataframe(court_stats.style.background_gradient(cmap='Blues'), use_container_width=True)
        
#         with tab2:
#             st.subheader("Success Rate Analysis")
            
#             col1, col2 = st.columns(2)
            
#             with col1:
#                 # Success rate by petitioner type
#                 st.write("**Success Rate by Petitioner Type:**")
#                 success_rates = self.court_data.groupby('petitioner_type')['judgment'].apply(
#                     lambda x: (x == 'Allowed').mean() * 100
#                 ).sort_values(ascending=False)
                
#                 fig = px.bar(x=success_rates.values, y=success_rates.index, 
#                             orientation='h',
#                             title='Case Success Rate by Petitioner Type',
#                             labels={'x': 'Success Rate (%)', 'y': 'Petitioner Type'})
#                 st.plotly_chart(fig, use_container_width=True)
            
#             with col2:
#                 # Success rate by case type
#                 st.write("**Success Rate by Case Type:**")
#                 case_success = self.court_data.groupby('case_type')['judgment'].apply(
#                     lambda x: (x == 'Allowed').mean() * 100
#                 ).sort_values(ascending=False)
                
#                 fig = px.bar(x=case_success.values, y=case_success.index,
#                             orientation='h',
#                             title='Success Rate by Case Type',
#                             labels={'x': 'Success Rate (%)', 'y': 'Case Type'})
#                 st.plotly_chart(fig, use_container_width=True)
        
#         with tab3:
#             st.subheader("Temporal Analysis")
            
#             # Cases over time
#             yearly_cases = self.court_data.groupby('filing_year').size()
#             fig = px.line(x=yearly_cases.index, y=yearly_cases.values, 
#                          markers=True,
#                          title='Environmental Cases Filed per Year',
#                          labels={'x': 'Year', 'y': 'Number of Cases'})
#             st.plotly_chart(fig, use_container_width=True)
            
#             # Success rate trends
#             yearly_success = self.court_data.groupby('filing_year')['judgment'].apply(
#                 lambda x: (x == 'Allowed').mean() * 100
#             )
            
#             fig = px.line(x=yearly_success.index, y=yearly_success.values,
#                          markers=True,
#                          title='Success Rate of Environmental Cases Over Time',
#                          labels={'x': 'Year', 'y': 'Success Rate (%)'})
#             st.plotly_chart(fig, use_container_width=True)
    
#     def show_integrated_analysis(self):
#         """Show integrated analysis"""
#         st.markdown('<h2 class="section-header">🔗 Integrated Analysis</h2>', unsafe_allow_html=True)
        
#         # Create simple integration
#         city_pollution = self.pollution_data.groupby('city')['pm2_5'].mean().reset_index()
#         court_activity = self.court_data['court'].value_counts().reset_index()
#         court_activity.columns = ['court', 'case_count']
        
#         # Simple city-court mapping
#         city_court_mapping = {
#             'Delhi': 'Delhi High Court',
#             'Mumbai': 'Bombay High Court', 
#             'Chennai': 'Madras High Court',
#             'Kolkata': 'Kolkata High Court',
#             'Bengaluru': 'Karnataka High Court',
#             'Hyderabad': 'Telangana High Court'
#         }
        
#         city_pollution['court'] = city_pollution['city'].map(city_court_mapping)
#         integrated_data = pd.merge(city_pollution, court_activity, on='court', how='inner')
        
#         st.subheader("Integrated Dataset")
#         st.dataframe(integrated_data, use_container_width=True)
        
#         # Key correlations
#         st.subheader("Key Relationships")
        
#         if len(integrated_data) > 1:
#             pollution_case_corr = integrated_data['pm2_5'].corr(integrated_data['case_count'])
#             st.metric("Pollution-Court Cases Correlation", f"{pollution_case_corr:.3f}")
        
#         # Visualization
#         st.subheader("Pollution vs Court Activity")
#         fig = px.scatter(integrated_data, x='pm2_5', y='case_count', text='city',
#                         title='Pollution Levels vs Environmental Litigation',
#                         labels={'pm2_5': 'PM2.5 (μg/m³)', 'case_count': 'Number of Court Cases'})
#         fig.update_traces(textposition='top center')
#         st.plotly_chart(fig, use_container_width=True)
    
#     def show_predictive_models(self):
#         """Show predictive models"""
#         st.markdown('<h2 class="section-header">🤖 Predictive Models</h2>', unsafe_allow_html=True)
        
#         st.info("""
#         **Predictive Modeling Features:**
#         - Pollution level prediction using Random Forest
#         - Court outcome prediction using classification
#         - Clustering analysis for city grouping
#         """)
        
#         if st.button("Run Sample Analysis"):
#             with st.spinner('Running analysis...'):
#                 # Simple analysis without external model files
#                 from sklearn.ensemble import RandomForestRegressor
#                 from sklearn.model_selection import train_test_split
                
#                 # Sample pollution prediction
#                 st.subheader("Pollution Prediction Model")
                
#                 # Prepare sample features
#                 features = self.pollution_data[['latitude', 'longitude', 'population_density']].copy()
#                 features = pd.get_dummies(features.join(pd.get_dummies(self.pollution_data['income_level'])))
#                 target = self.pollution_data['pm2_5']
                
#                 # Simple model
#                 X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42)
#                 model = RandomForestRegressor(n_estimators=10, random_state=42)
#                 model.fit(X_train, y_train)
#                 score = model.score(X_test, y_test)
                
#                 st.metric("Model R² Score", f"{score:.3f}")
#                 st.success("Sample pollution prediction model executed successfully!")
    
#     def show_visualizations(self):
#         """Show interactive visualizations"""
#         st.markdown('<h2 class="section-header">📊 Interactive Visualizations</h2>', unsafe_allow_html=True)
        
#         st.write("Generate interactive visualizations to explore the data:")
        
#         col1, col2 = st.columns(2)
        
#         with col1:
#             if st.button("🌍 Pollution Map"):
#                 with st.spinner('Creating interactive pollution map...'):
#                     city_avg = self.pollution_data.groupby('city').agg({
#                         'pm2_5': 'mean', 'latitude': 'first', 'longitude': 'first'
#                     }).reset_index()
                    
#                     fig = px.scatter_mapbox(city_avg,
#                                            lat="latitude",
#                                            lon="longitude",
#                                            size="pm2_5",
#                                            color="pm2_5",
#                                            hover_name="city",
#                                            color_continuous_scale="Viridis",
#                                            zoom=4,
#                                            mapbox_style="carto-positron",
#                                            title="PM2.5 Concentration Across Indian Cities")
#                     st.plotly_chart(fig, use_container_width=True)
        
#         with col2:
#             if st.button("📈 Pollution Trends"):
#                 with st.spinner('Creating pollution time series...'):
#                     self.pollution_data['month'] = self.pollution_data['date'].dt.month
#                     monthly_pollution = self.pollution_data.groupby('month')['pm2_5'].mean().reset_index()
                    
#                     fig = px.line(monthly_pollution, x='month', y='pm2_5', 
#                                  markers=True,
#                                  title='Monthly Average PM2.5 Trends',
#                                  labels={'month': 'Month', 'pm2_5': 'PM2.5 (μg/m³)'})
#                     st.plotly_chart(fig, use_container_width=True)
        
#         col3, col4 = st.columns(2)
        
#         with col3:
#             if st.button("⚖️ Court Cases Analysis"):
#                 with st.spinner('Creating court cases visualization...'):
#                     case_type_counts = self.court_data['case_type'].value_counts().reset_index()
#                     case_type_counts.columns = ['Case Type', 'Count']
                    
#                     fig = px.bar(case_type_counts, x='Case Type', y='Count',
#                                 title='Environmental Court Cases by Type',
#                                 color='Count')
#                     st.plotly_chart(fig, use_container_width=True)
        
#         with col4:
#             if st.button("🔗 Comparative Analysis"):
#                 with st.spinner('Creating comparative analysis...'):
#                     # Simple comparative analysis
#                     city_pollution = self.pollution_data.groupby('city')['pm2_5'].mean().reset_index()
                    
#                     fig = px.bar(city_pollution, x='city', y='pm2_5',
#                                 title='Pollution Levels by City',
#                                 labels={'city': 'City', 'pm2_5': 'PM2.5 (μg/m³)'},
#                                 color='pm2_5')
#                     st.plotly_chart(fig, use_container_width=True)
    
#     def show_recommendations(self):
#         """Show recommendations"""
#         st.markdown('<h2 class="section-header">💡 Recommendations & Insights</h2>', unsafe_allow_html=True)
        
#         # Calculate key metrics
#         low_income_pm25 = self.pollution_data[self.pollution_data['income_level'] == 'Low']['pm2_5'].mean()
#         high_income_pm25 = self.pollution_data[self.pollution_data['income_level'] == 'High']['pm2_5'].mean()
#         disparity_ratio = low_income_pm25 / high_income_pm25
        
#         ngo_success = (self.court_data[self.court_data['petitioner_type'] == 'NGO']['judgment'] == 'Allowed').mean() * 100
#         overall_success = (self.court_data['judgment'] == 'Allowed').mean() * 100
        
#         st.subheader("📊 Key Findings")
        
#         col1, col2 = st.columns(2)
        
#         with col1:
#             st.error(f"**Environmental Justice Issue**")
#             st.write(f"Low-income areas experience **{disparity_ratio:.1f}x** higher pollution levels")
#             st.write(f"• Low-income areas: {low_income_pm25:.1f} μg/m³ PM2.5")
#             st.write(f"• High-income areas: {high_income_pm25:.1f} μg/m³ PM2.5")
        
#         with col2:
#             st.success(f"**Judicial Effectiveness**")
#             st.write(f"NGOs have **{ngo_success:.1f}%** success rate in environmental cases")
#             st.write(f"• NGO success rate: {ngo_success:.1f}%")
#             st.write(f"• Overall success rate: {overall_success:.1f}%")
        
#         st.subheader("🎯 Policy Recommendations")
        
#         recommendations = [
#             "**Targeted Pollution Control:** Implement focused air quality improvements in low-income urban areas",
#             "**Environmental Justice Framework:** Develop policies addressing disproportionate pollution exposure",
#             "**Legal Aid Enhancement:** Strengthen support for environmental public interest litigation",
#             "**Judicial Capacity Building:** Establish specialized environmental courts",
#             "**Data-Driven Monitoring:** Create real-time pollution monitoring systems"
#         ]
        
#         for i, rec in enumerate(recommendations, 1):
#             st.markdown(f"<div class='recommendation-box'>{i}. {rec}</div>", unsafe_allow_html=True)
        
#         st.subheader("🔧 Technical Recommendations")
        
#         tech_recommendations = [
#             "**AI-Powered Early Warning:** Develop predictive models for pollution hotspots",
#             "**Digital Justice Platform:** Create online portal for case management",
#             "**Community Engagement:** Implement mobile apps for pollution reporting",
#             "**Interagency Coordination:** Establish integrated data sharing systems"
#         ]
        
#         for i, rec in enumerate(tech_recommendations, 1):
#             st.markdown(f"<div class='recommendation-box'>{i}. {rec}</div>", unsafe_allow_html=True)
        
#         st.subheader("📈 Expected Impact")
        
#         impacts = [
#             "**Reduced Pollution Disparities:** 20-30% reduction in pollution exposure gaps within 2 years",
#             "**Improved Judicial Efficiency:** 40% faster case disposal for environmental matters",
#             "**Enhanced Public Awareness:** Increased community participation in environmental protection",
#             "**Data-Driven Policy Making:** Evidence-based interventions for maximum impact"
#         ]
        
#         for impact in impacts:
#             st.info(impact)

# # Run the app
# if __name__ == "__main__":
#     app = EnvironmentalJusticeApp()
#     app.run()


# # updated feature code 

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from data_loader import DataLoader
from config import Config

# Set page configuration
st.set_page_config(
    page_title="AI for Environmental Justice",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 2rem;
        color: #2e86ab;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
        margin: 0.5rem 0;
    }
    .insight-box {
        background-color: #e8f4fd;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #ff6b6b;
        margin: 0.5rem 0;
    }
    .recommendation-box {
        background-color: #f0f8f0;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #28a745;
        margin: 0.5rem 0;
    }
    .aqi-good { background-color: #00e400; color: white; padding: 0.5rem; border-radius: 0.5rem; }
    .aqi-moderate { background-color: #ffff00; color: black; padding: 0.5rem; border-radius: 0.5rem; }
    .aqi-unhealthy-sensitive { background-color: #ff7e00; color: white; padding: 0.5rem; border-radius: 0.5rem; }
    .aqi-unhealthy { background-color: #ff0000; color: white; padding: 0.5rem; border-radius: 0.5rem; }
    .aqi-very-unhealthy { background-color: #8f3f97; color: white; padding: 0.5rem; border-radius: 0.5rem; }
    .aqi-hazardous { background-color: #7e0023; color: white; padding: 0.5rem; border-radius: 0.5rem; }
</style>
""", unsafe_allow_html=True)

class AQIAnalyzer:
    """Class to calculate and analyze AQI"""
    
    @staticmethod
    def calculate_aqi(pm25, pm10, no2, so2, co, o3):
        """Calculate AQI based on pollutant concentrations"""
        def get_aqi_value(concentration, breakpoints):
            for i in range(len(breakpoints) - 1):
                if breakpoints[i][0] <= concentration <= breakpoints[i][1]:
                    return i * 50 + ((concentration - breakpoints[i][0]) / 
                                   (breakpoints[i][1] - breakpoints[i][0])) * 50
            return 500
        
        # AQI breakpoints for different pollutants (Indian standards)
        pm25_breakpoints = [(0, 30), (31, 60), (61, 90), (91, 120), (121, 250), (251, 500)]
        pm10_breakpoints = [(0, 50), (51, 100), (101, 250), (251, 350), (351, 430), (431, 500)]
        no2_breakpoints = [(0, 40), (41, 80), (81, 180), (181, 280), (281, 400), (401, 500)]
        so2_breakpoints = [(0, 40), (41, 80), (81, 380), (381, 800), (801, 1600), (1601, 500)]
        co_breakpoints = [(0, 1), (1.1, 2), (2.1, 10), (10.1, 17), (17.1, 34), (34.1, 50)]
        o3_breakpoints = [(0, 50), (51, 100), (101, 168), (169, 208), (209, 748), (749, 500)]
        
        aqi_values = [
            get_aqi_value(pm25, pm25_breakpoints),
            get_aqi_value(pm10, pm10_breakpoints),
            get_aqi_value(no2, no2_breakpoints),
            get_aqi_value(so2, so2_breakpoints),
            get_aqi_value(co, co_breakpoints),
            get_aqi_value(o3, o3_breakpoints)
        ]
        
        overall_aqi = max(aqi_values)
        return overall_aqi, aqi_values
    
    @staticmethod
    def get_aqi_category(aqi):
        """Get AQI category and health implications"""
        if aqi <= 50:
            return "Good", "Satisfactory air quality with little health risk"
        elif aqi <= 100:
            return "Moderate", "Acceptable air quality"
        elif aqi <= 200:
            return "Unhealthy for Sensitive Groups", "Members of sensitive groups may experience health effects"
        elif aqi <= 300:
            return "Unhealthy", "Everyone may begin to experience health effects"
        elif aqi <= 400:
            return "Very Unhealthy", "Health warnings of emergency conditions"
        else:
            return "Hazardous", "Health alert: everyone may experience serious health effects"
    
    @staticmethod
    def get_precautions(aqi_category, dominant_pollutant):
        """Get health precautions based on AQI category"""
        precautions = {
            "Good": [
                "No precautions needed",
                "Ideal for outdoor activities",
                "Good time for exercise and sports"
            ],
            "Moderate": [
                "Unusually sensitive people should consider reducing prolonged outdoor exertion",
                "Generally acceptable for most activities",
                "Monitor if you have respiratory conditions"
            ],
            "Unhealthy for Sensitive Groups": [
                "Sensitive groups should reduce outdoor activities",
                "People with heart or lung disease, older adults, and children should limit exertion",
                "Consider wearing N95 masks if sensitive"
            ],
            "Unhealthy": [
                "Everyone should reduce outdoor activities",
                "Avoid prolonged exertion",
                "Sensitive groups should avoid outdoor activities",
                "Wear N95 masks outdoors",
                "Use air purifiers indoors"
            ],
            "Very Unhealthy": [
                "Avoid all outdoor activities",
                "Stay indoors with windows closed",
                "Use air purifiers with HEPA filters",
                "Sensitive groups should take extra precautions",
                "Consider relocating if conditions persist"
            ],
            "Hazardous": [
                "EMERGENCY CONDITIONS: Avoid all outdoor activities",
                "Stay indoors with windows and doors closed",
                "Use high-efficiency air purifiers",
                "Wear N95 masks even indoors if air quality is poor",
                "Consider temporary relocation"
            ]
        }
        
        specific_precautions = precautions.get(aqi_category, precautions["Moderate"])
        
        # Add pollutant-specific precautions
        pollutant_specific = {
            "PM2.5": ["Use air purifiers with HEPA filters", "Avoid burning candles/incense", "Ventilate when outdoor air is cleaner"],
            "PM10": ["Dust surfaces regularly", "Use doormats to reduce dust", "Avoid dry sweeping"],
            "NO2": ["Avoid gas stoves if possible", "Ensure proper ventilation", "Monitor asthma symptoms"],
            "SO2": ["Stay indoors during high pollution", "Use air purifiers with activated carbon", "Monitor respiratory symptoms"],
            "CO": ["Ensure proper ventilation", "Check gas appliances", "Install CO detectors"],
            "O3": ["Limit outdoor activities during afternoon", "Exercise in morning/evening", "Stay in air-conditioned spaces"]
        }
        
        specific_precautions.extend(pollutant_specific.get(dominant_pollutant, []))
        return specific_precautions

class EnvironmentalJusticeApp:
    def __init__(self):
        self.config = Config()
        self.loader = DataLoader()
        self.aqi_analyzer = AQIAnalyzer()
        self.pollution_data = None
        self.court_data = None
        
    def load_data(self):
        """Load sample data"""
        pollution_data = self.loader.load_air_quality_data(5000)
        court_data = self.loader.load_court_cases_data(300)
        return pollution_data, court_data
        
    def run(self):
        """Main application"""
        # Header
        st.markdown('<h1 class="main-header">🌍 AI for Environmental Justice</h1>', unsafe_allow_html=True)
        st.markdown("### Mapping Pollution Exposure Disparities & Analyzing Environmental Court Rulings")
        
        # Sidebar
        st.sidebar.title("Navigation")
        app_mode = st.sidebar.selectbox(
            "Choose Analysis Module",
            ["Overview", "Pollution Analysis", "Court Cases Analysis", 
             "Integrated Analysis", "AQI Calculator", "Visualizations", "Recommendations"]
        )
        
        # Load data
        if self.pollution_data is None or self.court_data is None:
            with st.spinner('Loading data...'):
                self.pollution_data, self.court_data = self.load_data()
        
        # Route to appropriate module
        if app_mode == "Overview":
            self.show_overview()
        elif app_mode == "Pollution Analysis":
            self.show_pollution_analysis()
        elif app_mode == "Court Cases Analysis":
            self.show_court_analysis()
        elif app_mode == "Integrated Analysis":
            self.show_integrated_analysis()
        elif app_mode == "AQI Calculator":
            self.show_aqi_calculator()
        elif app_mode == "Visualizations":
            self.show_visualizations()
        elif app_mode == "Recommendations":
            self.show_recommendations()
    
    def show_overview(self):
        """Show project overview"""
        st.markdown('<h2 class="section-header">📊 Project Overview</h2>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🌫️ Air Quality Data")
            st.write(f"**Total Records:** {len(self.pollution_data):,}")
            st.write(f"**Cities Covered:** {len(self.pollution_data['city'].unique())}")
            st.write(f"**Time Period:** {self.pollution_data['date'].min().date()} to {self.pollution_data['date'].max().date()}")
            
            # Key pollution metrics
            avg_pm25 = self.pollution_data['pm2_5'].mean()
            max_pm25 = self.pollution_data['pm2_5'].max()
            st.metric("Average PM2.5", f"{avg_pm25:.1f} μg/m³")
            st.metric("Maximum PM2.5", f"{max_pm25:.1f} μg/m³")
            
            # Cities list
            st.subheader("Cities Analyzed")
            cities = list(self.pollution_data['city'].unique())
            st.write(", ".join(cities))
            
        with col2:
            st.subheader("⚖️ Court Cases Data")
            st.write(f"**Total Cases:** {len(self.court_data):,}")
            st.write(f"**Courts Covered:** {len(self.court_data['court'].unique())}")
            st.write(f"**Case Types:** {len(self.court_data['case_type'].unique())}")
            
            # Key court metrics
            success_rate = (self.court_data['judgment'] == 'Allowed').mean() * 100
            avg_duration = self.court_data['case_duration_days'].mean()
            st.metric("Case Success Rate", f"{success_rate:.1f}%")
            st.metric("Average Case Duration", f"{avg_duration:.1f} days")
            
            # Courts list
            st.subheader("Courts Analyzed")
            courts = list(self.court_data['court'].unique())
            for court in courts:
                st.write(f"• {court}")
        
        # Quick insights
        st.markdown("---")
        st.subheader("🚨 Key Insights at a Glance")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            # Pollution disparity
            low_income_pm25 = self.pollution_data[self.pollution_data['income_level'] == 'Low']['pm2_5'].mean()
            high_income_pm25 = self.pollution_data[self.pollution_data['income_level'] == 'High']['pm2_5'].mean()
            disparity_ratio = low_income_pm25 / high_income_pm25
            
            st.metric("Pollution Disparity Ratio", f"{disparity_ratio:.1f}x", 
                     help="Low-income areas experience this many times higher pollution")
        
        with col2:
            # NGO effectiveness
            ngo_success = (self.court_data[self.court_data['petitioner_type'] == 'NGO']['judgment'] == 'Allowed').mean() * 100
            overall_success = (self.court_data['judgment'] == 'Allowed').mean() * 100
            ngo_advantage = ngo_success - overall_success
            
            st.metric("NGO Success Advantage", f"+{ngo_advantage:.1f}%",
                     help="NGOs have higher success rate than overall average")
        
        with col3:
            # Most common case type
            common_case = self.court_data['case_type'].value_counts().index[0]
            common_count = self.court_data['case_type'].value_counts().iloc[0]
            st.metric("Most Common Case Type", common_case,
                     help=f"{common_count} cases")
        
        with col4:
            # Most polluted city
            city_pollution = self.pollution_data.groupby('city')['pm2_5'].mean()
            most_polluted = city_pollution.idxmax()
            most_polluted_value = city_pollution.max()
            st.metric("Most Polluted City", most_polluted,
                     help=f"PM2.5: {most_polluted_value:.1f} μg/m³")
        
        # Data preview
        st.markdown("---")
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Air Quality Data Preview")
            st.dataframe(self.pollution_data.head(10), use_container_width=True)
            
        with col2:
            st.subheader("Court Cases Data Preview")
            st.dataframe(self.court_data.head(10), use_container_width=True)
    
    def show_pollution_analysis(self):
        """Show pollution analysis"""
        st.markdown('<h2 class="section-header">🌫️ Pollution Analysis</h2>', unsafe_allow_html=True)
        
        tab1, tab2, tab3, tab4 = st.tabs(["Basic Statistics", "Environmental Justice", "Spatial Analysis", "Detailed Analysis"])
        
        with tab1:
            st.subheader("Basic Statistics")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Summary statistics
                st.write("**Pollution Parameters Summary:**")
                summary_stats = self.pollution_data[['pm2_5', 'pm10', 'no2', 'so2', 'co', 'o3']].describe()
                st.dataframe(summary_stats, use_container_width=True)
            
            with col2:
                # Cities exceeding thresholds
                st.write("**Cities Exceeding WHO PM2.5 Guidelines (25 μg/m³):**")
                cities_above = self.pollution_data.groupby('city').apply(
                    lambda x: (x['pm2_5'] > self.config.PM25_THRESHOLD).mean() * 100
                ).sort_values(ascending=False)
                
                for city, percent in cities_above.items():
                    st.write(f"**{city}:** {percent:.1f}% of readings above threshold")
            
            # Correlation heatmap
            st.subheader("Pollution Parameters Correlation")
            pollution_correlation = self.pollution_data[['pm2_5', 'pm10', 'no2', 'so2', 'co', 'o3']].corr()
            fig, ax = plt.subplots(figsize=(10, 8))
            sns.heatmap(pollution_correlation, annot=True, cmap='coolwarm', center=0, ax=ax)
            st.pyplot(fig)
        
        with tab2:
            st.subheader("Environmental Justice Analysis")
            
            # Pollution by income level
            income_pollution = self.pollution_data.groupby('income_level').agg({
                'pm2_5': ['mean', 'std', 'count'],
                'pm10': ['mean', 'std'],
                'no2': ['mean', 'std']
            }).round(2)
            
            st.write("**Pollution Levels by Income Group:**")
            st.dataframe(income_pollution, use_container_width=True)
            
            # Visualization
            col1, col2 = st.columns(2)
            
            with col1:
                # Box plot
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.boxplot(data=self.pollution_data, x='income_level', y='pm2_5', ax=ax)
                ax.set_yscale('log')
                ax.set_title('PM2.5 Distribution by Income Level')
                ax.set_ylabel('PM2.5 (μg/m³)')
                st.pyplot(fig)
            
            with col2:
                # Disparity ratio
                base_level = self.pollution_data[self.pollution_data['income_level'] == 'High']['pm2_5'].mean()
                income_groups = self.pollution_data['income_level'].unique()
                disparity_ratios = []
                
                for income_level in income_groups:
                    ratio = self.pollution_data[self.pollution_data['income_level'] == income_level]['pm2_5'].mean() / base_level
                    disparity_ratios.append(ratio)
                
                fig, ax = plt.subplots(figsize=(10, 6))
                bars = ax.bar(income_groups, disparity_ratios, color=['red', 'orange', 'green'])
                ax.axhline(y=1, color='black', linestyle='--', alpha=0.5)
                ax.set_title('Pollution Disparity Ratio\n(Relative to High Income)')
                ax.set_ylabel('Ratio')
                
                # Add value labels on bars
                for bar, ratio in zip(bars, disparity_ratios):
                    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05, 
                           f'{ratio:.1f}x', ha='center', va='bottom')
                
                st.pyplot(fig)
        
        with tab3:
            st.subheader("Spatial Analysis")
            
            # Interactive map
            st.write("**Interactive Pollution Map:**")
            city_avg = self.pollution_data.groupby('city').agg({
                'pm2_5': 'mean', 'latitude': 'first', 'longitude': 'first'
            }).reset_index()
            
            fig = px.scatter_mapbox(city_avg,
                                   lat="latitude",
                                   lon="longitude",
                                   size="pm2_5",
                                   color="pm2_5",
                                   hover_name="city",
                                   color_continuous_scale="Viridis",
                                   zoom=4,
                                   mapbox_style="carto-positron",
                                   title="PM2.5 Concentration Across Indian Cities")
            st.plotly_chart(fig, use_container_width=True)
            
            # City-wise comparison
            st.subheader("City-wise Pollution Comparison")
            city_avg = self.pollution_data.groupby('city').agg({
                'pm2_5': 'mean',
                'pm10': 'mean',
                'no2': 'mean'
            }).reset_index()
            
            fig = go.Figure()
            fig.add_trace(go.Bar(name='PM2.5', x=city_avg['city'], y=city_avg['pm2_5']))
            fig.add_trace(go.Bar(name='PM10', x=city_avg['city'], y=city_avg['pm10']))
            fig.add_trace(go.Bar(name='NO2', x=city_avg['city'], y=city_avg['no2']))
            
            fig.update_layout(title='Average Pollution Levels by City',
                             xaxis_title='City',
                             yaxis_title='Concentration (μg/m³)',
                             barmode='group')
            st.plotly_chart(fig, use_container_width=True)
        
        with tab4:
            st.subheader("Detailed Pollution Analysis")
            
            # Temporal analysis
            st.write("**Temporal Trends:**")
            self.pollution_data['month'] = self.pollution_data['date'].dt.month
            monthly_pollution = self.pollution_data.groupby('month')['pm2_5'].mean()
            
            fig, ax = plt.subplots(figsize=(12, 6))
            ax.plot(monthly_pollution.index, monthly_pollution.values, marker='o', linewidth=2)
            ax.set_title('Monthly Average PM2.5')
            ax.set_xlabel('Month')
            ax.set_ylabel('PM2.5 (μg/m³)')
            ax.grid(True, alpha=0.3)
            ax.set_xticks(range(1, 13))
            st.pyplot(fig)
            
            # Pollution by city and income
            st.write("**Pollution by City and Income Level:**")
            city_income_pollution = self.pollution_data.groupby(['city', 'income_level'])['pm2_5'].mean().unstack()
            st.dataframe(city_income_pollution.style.background_gradient(cmap='Reds'), use_container_width=True)
    
    def show_court_analysis(self):
        """Show court cases analysis"""
        st.markdown('<h2 class="section-header">⚖️ Court Cases Analysis</h2>', unsafe_allow_html=True)
        
        tab1, tab2, tab3 = st.tabs(["Case Overview", "Success Analysis", "Temporal Analysis"])
        
        with tab1:
            st.subheader("Case Distribution Overview")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Case types distribution
                st.write("**Case Types Distribution:**")
                case_type_counts = self.court_data['case_type'].value_counts()
                fig = px.pie(values=case_type_counts.values, 
                            names=case_type_counts.index,
                            title='Distribution of Case Types')
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Judgment distribution
                st.write("**Judgment Distribution:**")
                judgment_counts = self.court_data['judgment'].value_counts()
                fig = px.pie(values=judgment_counts.values,
                            names=judgment_counts.index,
                            title='Distribution of Judgments')
                st.plotly_chart(fig, use_container_width=True)
            
            # Court-wise statistics
            st.subheader("Court-wise Statistics")
            court_stats = self.court_data.groupby('court').agg({
                'case_id': 'count',
                'judgment': lambda x: (x == 'Allowed').mean() * 100,
                'case_duration_days': 'mean',
                'environmental_impact_score': 'mean'
            }).round(2)
            
            court_stats.columns = ['Total Cases', 'Success Rate %', 'Avg Duration Days', 'Avg Impact Score']
            st.dataframe(court_stats.style.background_gradient(cmap='Blues'), use_container_width=True)
        
        with tab2:
            st.subheader("Success Rate Analysis")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Success rate by petitioner type
                st.write("**Success Rate by Petitioner Type:**")
                success_rates = self.court_data.groupby('petitioner_type')['judgment'].apply(
                    lambda x: (x == 'Allowed').mean() * 100
                ).sort_values(ascending=False)
                
                fig = px.bar(x=success_rates.values, y=success_rates.index, 
                            orientation='h',
                            title='Case Success Rate by Petitioner Type',
                            labels={'x': 'Success Rate (%)', 'y': 'Petitioner Type'})
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Success rate by case type
                st.write("**Success Rate by Case Type:**")
                case_success = self.court_data.groupby('case_type')['judgment'].apply(
                    lambda x: (x == 'Allowed').mean() * 100
                ).sort_values(ascending=False)
                
                fig = px.bar(x=case_success.values, y=case_success.index,
                            orientation='h',
                            title='Success Rate by Case Type',
                            labels={'x': 'Success Rate (%)', 'y': 'Case Type'})
                st.plotly_chart(fig, use_container_width=True)
        
        with tab3:
            st.subheader("Temporal Analysis")
            
            # Cases over time
            yearly_cases = self.court_data.groupby('filing_year').size()
            fig = px.line(x=yearly_cases.index, y=yearly_cases.values, 
                         markers=True,
                         title='Environmental Cases Filed per Year',
                         labels={'x': 'Year', 'y': 'Number of Cases'})
            st.plotly_chart(fig, use_container_width=True)
            
            # Success rate trends
            yearly_success = self.court_data.groupby('filing_year')['judgment'].apply(
                lambda x: (x == 'Allowed').mean() * 100
            )
            
            fig = px.line(x=yearly_success.index, y=yearly_success.values,
                         markers=True,
                         title='Success Rate of Environmental Cases Over Time',
                         labels={'x': 'Year', 'y': 'Success Rate (%)'})
            st.plotly_chart(fig, use_container_width=True)
    
    def show_integrated_analysis(self):
        """Show integrated analysis"""
        st.markdown('<h2 class="section-header">🔗 Integrated Analysis</h2>', unsafe_allow_html=True)
        
        # Create simple integration
        city_pollution = self.pollution_data.groupby('city')['pm2_5'].mean().reset_index()
        court_activity = self.court_data['court'].value_counts().reset_index()
        court_activity.columns = ['court', 'case_count']
        
        # Simple city-court mapping
        city_court_mapping = {
            'Delhi': 'Delhi High Court',
            'Mumbai': 'Bombay High Court', 
            'Chennai': 'Madras High Court',
            'Kolkata': 'Kolkata High Court',
            'Bengaluru': 'Karnataka High Court',
            'Hyderabad': 'Telangana High Court'
        }
        
        city_pollution['court'] = city_pollution['city'].map(city_court_mapping)
        integrated_data = pd.merge(city_pollution, court_activity, on='court', how='inner')
        
        st.subheader("Integrated Dataset")
        st.dataframe(integrated_data, use_container_width=True)
        
        # Key correlations
        st.subheader("Key Relationships")
        
        if len(integrated_data) > 1:
            pollution_case_corr = integrated_data['pm2_5'].corr(integrated_data['case_count'])
            st.metric("Pollution-Court Cases Correlation", f"{pollution_case_corr:.3f}")
        
        # Visualization
        st.subheader("Pollution vs Court Activity")
        fig = px.scatter(integrated_data, x='pm2_5', y='case_count', text='city',
                        title='Pollution Levels vs Environmental Litigation',
                        labels={'pm2_5': 'PM2.5 (μg/m³)', 'case_count': 'Number of Court Cases'})
        fig.update_traces(textposition='top center')
        st.plotly_chart(fig, use_container_width=True)
    
    def show_aqi_calculator(self):
        """Show AQI calculator with user input"""
        st.markdown('<h2 class="section-header">🌫️ AQI Calculator & Health Advisor</h2>', unsafe_allow_html=True)
        
        st.info("""
        **Enter your city's air quality data to calculate AQI and get health recommendations.**
        This tool helps you understand air quality levels and take appropriate precautions.
        """)
        
        # User input form
        with st.form("aqi_calculator"):
            st.subheader("📊 Enter Air Quality Parameters")
            
            col1, col2 = st.columns(2)
            
            with col1:
                city_name = st.text_input("City Name", "New Delhi")
                pm25 = st.number_input("PM2.5 (μg/m³)", min_value=0.0, max_value=500.0, value=45.0, step=1.0,
                                      help="Fine particulate matter - most harmful to health")
                pm10 = st.number_input("PM10 (μg/m³)", min_value=0.0, max_value=500.0, value=80.0, step=1.0,
                                     help="Coarse particulate matter")
                no2 = st.number_input("NO₂ (μg/m³)", min_value=0.0, max_value=400.0, value=30.0, step=1.0,
                                    help="Nitrogen Dioxide - from vehicles and industry")
            
            with col2:
                so2 = st.number_input("SO₂ (μg/m³)", min_value=0.0, max_value=500.0, value=15.0, step=1.0,
                                    help="Sulfur Dioxide - from burning fossil fuels")
                co = st.number_input("CO (mg/m³)", min_value=0.0, max_value=50.0, value=1.0, step=0.1,
                                   help="Carbon Monoxide - from incomplete combustion")
                o3 = st.number_input("O₃ (μg/m³)", min_value=0.0, max_value=500.0, value=50.0, step=1.0,
                                   help="Ozone - ground level pollutant")
                population_density = st.selectbox("Population Density", 
                                                ["Low", "Medium", "High", "Very High"], 
                                                index=2)
            
            # Additional context
            st.subheader("🏭 Additional Context")
            col3, col4 = st.columns(2)
            
            with col3:
                industrial_activity = st.selectbox("Industrial Activity Level", 
                                                 ["Low", "Medium", "High", "Very High"], 
                                                 index=1)
                traffic_density = st.selectbox("Traffic Density", 
                                             ["Low", "Medium", "High", "Very High"], 
                                             index=2)
            
            with col4:
                green_cover = st.selectbox("Green Cover/Parks", 
                                         ["Poor", "Average", "Good", "Excellent"], 
                                         index=1)
                monitoring_stations = st.number_input("Number of Monitoring Stations", 
                                                    min_value=0, max_value=50, value=5)
            
            submitted = st.form_submit_button("Calculate AQI & Get Recommendations")
        
        if submitted:
            with st.spinner('Analyzing air quality data...'):
                # Calculate AQI
                aqi, pollutant_aqis = self.aqi_analyzer.calculate_aqi(pm25, pm10, no2, so2, co, o3)
                category, description = self.aqi_analyzer.get_aqi_category(aqi)
                
                # Find dominant pollutant
                pollutants = ["PM2.5", "PM10", "NO2", "SO2", "CO", "O3"]
                dominant_idx = pollutant_aqis.index(max(pollutant_aqis))
                dominant_pollutant = pollutants[dominant_idx]
                
                # Get precautions
                precautions = self.aqi_analyzer.get_precautions(category, dominant_pollutant)
                
                # Display results
                st.markdown("---")
                st.subheader(f"📈 AQI Analysis for {city_name}")
                
                # AQI Display with color coding
                aqi_class = f"aqi-{category.lower().replace(' ', '-').replace('for-sensitive-groups', 'sensitive')}"
                st.markdown(f'<div class="{aqi_class}"><h3>AQI: {aqi:.0f} - {category}</h3></div>', 
                           unsafe_allow_html=True)
                st.write(f"**Health Impact:** {description}")
                st.write(f"**Dominant Pollutant:** {dominant_pollutant}")
                
                # Pollutant breakdown
                st.subheader("🔬 Pollutant-wise AQI Contribution")
                pollutant_data = {
                    'Pollutant': pollutants,
                    'Concentration': [pm25, pm10, no2, so2, co, o3],
                    'AQI Contribution': pollutant_aqis
                }
                pollutant_df = pd.DataFrame(pollutant_data)
                st.dataframe(pollutant_df.style.background_gradient(subset=['AQI Contribution'], cmap='Reds'))
                
                # Health Precautions
                st.subheader("🛡️ Health Precautions & Recommendations")
                
                col5, col6 = st.columns(2)
                
                with col5:
                    st.write("**Immediate Actions:**")
                    for i, precaution in enumerate(precautions[:4], 1):
                        st.write(f"{i}. {precaution}")
                
                with col6:
                    st.write("**Long-term Measures:**")
                    long_term_measures = [
                        "Plant air-purifying indoor plants",
                        "Use public transportation or carpool",
                        "Support green energy initiatives",
                        "Advocate for stricter emission controls",
                        "Participate in tree plantation drives"
                    ]
                    for i, measure in enumerate(long_term_measures, 1):
                        st.write(f"{i}. {measure}")
                
                # Risk Assessment
                st.subheader("🎯 Risk Assessment")
                
                risk_factors = []
                if pm25 > 35: risk_factors.append("High PM2.5 - linked to respiratory and cardiovascular diseases")
                if pm10 > 100: risk_factors.append("High PM10 - can cause breathing discomfort")
                if no2 > 40: risk_factors.append("Elevated NO2 - respiratory irritant")
                if so2 > 80: risk_factors.append("High SO2 - can aggravate asthma")
                if co > 2: risk_factors.append("Elevated CO - reduces oxygen carrying capacity")
                if o3 > 100: risk_factors.append("High O3 - can cause lung tissue damage")
                
                if risk_factors:
                    st.warning("**High Risk Factors Detected:**")
                    for factor in risk_factors:
                        st.write(f"• {factor}")
                else:
                    st.success("**No major risk factors detected**")
                
                # Comparative Analysis
                st.subheader("📊 Comparative Analysis")
                
                # Compare with Indian cities average
                avg_pm25_india = self.pollution_data['pm2_5'].mean()
                avg_pm10_india = self.pollution_data['pm10'].mean()
                
                col7, col8 = st.columns(2)
                
                with col7:
                    st.metric("Your PM2.5", f"{pm25:.1f} μg/m³", 
                             delta=f"{(pm25 - avg_pm25_india):.1f} vs India avg")
                
                with col8:
                    st.metric("Your PM10", f"{pm10:.1f} μg/m³", 
                             delta=f"{(pm10 - avg_pm10_india):.1f} vs India avg")
                
                # Environmental Justice Considerations
                st.subheader("⚖️ Environmental Justice Considerations")
                
                justice_notes = []
                if industrial_activity in ["High", "Very High"]:
                    justice_notes.append("High industrial activity may disproportionately affect nearby communities")
                if traffic_density in ["High", "Very High"]:
                    justice_notes.append("High traffic areas often affect low-income neighborhoods more")
                if green_cover in ["Poor", "Average"]:
                    justice_notes.append("Limited green cover reduces natural air purification")
                
                for note in justice_notes:
                    st.info(f"• {note}")
                
                # Downloadable Report
                st.subheader("📥 Download Report")
                
                report_data = {
                    'City': [city_name],
                    'Overall AQI': [aqi],
                    'AQI Category': [category],
                    'Dominant Pollutant': [dominant_pollutant],
                    'PM2.5': [pm25],
                    'PM10': [pm10],
                    'NO2': [no2],
                    'SO2': [so2],
                    'CO': [co],
                    'O3': [o3],
                    'Population Density': [population_density],
                    'Industrial Activity': [industrial_activity],
                    'Traffic Density': [traffic_density],
                    'Green Cover': [green_cover]
                }
                
                report_df = pd.DataFrame(report_data)
                csv = report_df.to_csv(index=False)
                
                st.download_button(
                    label="Download AQI Report as CSV",
                    data=csv,
                    file_name=f"aqi_report_{city_name.replace(' ', '_')}.csv",
                    mime="text/csv"
                )
                
                st.balloons()
                st.success("AQI analysis completed successfully! 🎉")
    
    def show_visualizations(self):
        """Show interactive visualizations"""
        st.markdown('<h2 class="section-header">📊 Interactive Visualizations</h2>', unsafe_allow_html=True)
        
        st.write("Generate interactive visualizations to explore the data:")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🌍 Pollution Map"):
                with st.spinner('Creating interactive pollution map...'):
                    city_avg = self.pollution_data.groupby('city').agg({
                        'pm2_5': 'mean', 'latitude': 'first', 'longitude': 'first'
                    }).reset_index()
                    
                    fig = px.scatter_mapbox(city_avg,
                                           lat="latitude",
                                           lon="longitude",
                                           size="pm2_5",
                                           color="pm2_5",
                                           hover_name="city",
                                           color_continuous_scale="Viridis",
                                           zoom=4,
                                           mapbox_style="carto-positron",
                                           title="PM2.5 Concentration Across Indian Cities")
                    st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            if st.button("📈 Pollution Trends"):
                with st.spinner('Creating pollution time series...'):
                    self.pollution_data['month'] = self.pollution_data['date'].dt.month
                    monthly_pollution = self.pollution_data.groupby('month')['pm2_5'].mean().reset_index()
                    
                    fig = px.line(monthly_pollution, x='month', y='pm2_5', 
                                 markers=True,
                                 title='Monthly Average PM2.5 Trends',
                                 labels={'month': 'Month', 'pm2_5': 'PM2.5 (μg/m³)'})
                    st.plotly_chart(fig, use_container_width=True)
        
        col3, col4 = st.columns(2)
        
        with col3:
            if st.button("⚖️ Court Cases Analysis"):
                with st.spinner('Creating court cases visualization...'):
                    case_type_counts = self.court_data['case_type'].value_counts().reset_index()
                    case_type_counts.columns = ['Case Type', 'Count']
                    
                    fig = px.bar(case_type_counts, x='Case Type', y='Count',
                                title='Environmental Court Cases by Type',
                                color='Count')
                    st.plotly_chart(fig, use_container_width=True)
        
        with col4:
            if st.button("🔗 Comparative Analysis"):
                with st.spinner('Creating comparative analysis...'):
                    # Simple comparative analysis
                    city_pollution = self.pollution_data.groupby('city')['pm2_5'].mean().reset_index()
                    
                    fig = px.bar(city_pollution, x='city', y='pm2_5',
                                title='Pollution Levels by City',
                                labels={'city': 'City', 'pm2_5': 'PM2.5 (μg/m³)'},
                                color='pm2_5')
                    st.plotly_chart(fig, use_container_width=True)
    
    def show_recommendations(self):
        """Show recommendations"""
        st.markdown('<h2 class="section-header">💡 Recommendations & Insights</h2>', unsafe_allow_html=True)
        
        # Calculate key metrics
        low_income_pm25 = self.pollution_data[self.pollution_data['income_level'] == 'Low']['pm2_5'].mean()
        high_income_pm25 = self.pollution_data[self.pollution_data['income_level'] == 'High']['pm2_5'].mean()
        disparity_ratio = low_income_pm25 / high_income_pm25
        
        ngo_success = (self.court_data[self.court_data['petitioner_type'] == 'NGO']['judgment'] == 'Allowed').mean() * 100
        overall_success = (self.court_data['judgment'] == 'Allowed').mean() * 100
        
        st.subheader("📊 Key Findings")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.error(f"**Environmental Justice Issue**")
            st.write(f"Low-income areas experience **{disparity_ratio:.1f}x** higher pollution levels")
            st.write(f"• Low-income areas: {low_income_pm25:.1f} μg/m³ PM2.5")
            st.write(f"• High-income areas: {high_income_pm25:.1f} μg/m³ PM2.5")
        
        with col2:
            st.success(f"**Judicial Effectiveness**")
            st.write(f"NGOs have **{ngo_success:.1f}%** success rate in environmental cases")
            st.write(f"• NGO success rate: {ngo_success:.1f}%")
            st.write(f"• Overall success rate: {overall_success:.1f}%")
        
        # st.subheader("🎯 Policy Recommendations")
        
        # recommendations = [
        #     "**Targeted Pollution Control:** Implement focused air quality improvements in low-income urban areas",
        #     "**Environmental Justice Framework:** Develop policies addressing disproportionate pollution exposure",
        #     "**Legal Aid Enhancement:** Strengthen support for environmental public interest litigation",
        #     "**Judicial Capacity Building:** Establish specialized environmental courts",
        #     "**Data-Driven Monitoring:** Create real-time pollution monitoring systems"
        # ]
        
        # for i, rec in enumerate(recommendations, 1):
        #     st.markdown(f"<div class='recommendation-box'>{i}. {rec}</div>", unsafe_allow_html=True)
        
        st.subheader("🎯 Policy Recommendations")

# Custom CSS to style the boxes and text color
        st.markdown("""
        <style>
        .recommendation-box {
            background-color: #e8f5e9;  /* light green background */
            color: black;               /* ✅ text color changed to black */
            padding: 10px;
            margin-bottom: 10px;
            border-radius: 8px;
            border-left: 5px solid #2e7d32;
            font-size: 16px;
            font-weight: 500;
        }
    </style>
""", unsafe_allow_html=True)

        recommendations = [
    "**Targeted Pollution Control:** Implement focused air quality improvements in low-income urban areas",
    "**Environmental Justice Framework:** Develop policies addressing disproportionate pollution exposure",
    "**Legal Aid Enhancement:** Strengthen support for environmental public interest litigation",
    "**Judicial Capacity Building:** Establish specialized environmental courts",
    "**Data-Driven Monitoring:** Create real-time pollution monitoring systems"
]

        for i, rec in enumerate(recommendations, 1):
            st.markdown(f"<div class='recommendation-box'>{i}. {rec}</div>", unsafe_allow_html=True)

        st.subheader("🔧 Technical Recommendations")
        
        tech_recommendations = [
            "**AI-Powered Early Warning:** Develop predictive models for pollution hotspots",
            "**Digital Justice Platform:** Create online portal for case management",
            "**Community Engagement:** Implement mobile apps for pollution reporting",
            "**Interagency Coordination:** Establish integrated data sharing systems"
        ]
        
        for i, rec in enumerate(tech_recommendations, 1):
            st.markdown(f"<div class='recommendation-box'>{i}. {rec}</div>", unsafe_allow_html=True)
        
        st.subheader("📈 Expected Impact")
        
        impacts = [
            "**Reduced Pollution Disparities:** 20-30% reduction in pollution exposure gaps within 2 years",
            "**Improved Judicial Efficiency:** 40% faster case disposal for environmental matters",
            "**Enhanced Public Awareness:** Increased community participation in environmental protection",
            "**Data-Driven Policy Making:** Evidence-based interventions for maximum impact"
        ]
        
        for impact in impacts:
            st.info(impact)

# Run the app
if __name__ == "__main__":
    app = EnvironmentalJusticeApp()
    app.run()