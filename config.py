# Configuration file for project parameters

class Config:
    # Data paths
    AIR_QUALITY_DATA_PATH = "data/air_quality_data.csv"
    COURT_CASES_DATA_PATH = "data/court_cases.csv"
    OUTPUT_PATH = "output/"
    
    # Analysis parameters
    RANDOM_STATE = 42
    TEST_SIZE = 0.2
    
    # Visualization settings
    PLOT_STYLE = "seaborn-v0_8"
    COLOR_PALETTE = "husl"
    
    # Pollution thresholds (WHO guidelines)
    PM25_THRESHOLD = 25  # μg/m³
    PM10_THRESHOLD = 50  # μg/m³
    NO2_THRESHOLD = 40   # μg/m³
    
    # Court analysis parameters
    CASE_TYPES = [
        'Air Pollution', 'Water Pollution', 'Deforestation', 
        'Wildlife Protection', 'Industrial Waste', 'Climate Change'
    ]
    
    COURTS = [
        'Delhi High Court', 'Bombay High Court', 'Madras High Court',
        'Kolkata High Court', 'Allahabad High Court', 'Karnataka High Court'
    ]

# City coordinates for India
CITY_COORDINATES = {
    'Delhi': (28.6139, 77.2090),
    'Mumbai': (19.0760, 72.8777),
    'Chennai': (13.0827, 80.2707),
    'Kolkata': (22.5726, 88.3639),
    'Bengaluru': (12.9716, 77.5946),
    'Hyderabad': (17.3850, 78.4867),
    'Ahmedabad': (23.0225, 72.5714),
    'Pune': (18.5204, 73.8567),
    'Jaipur': (26.9124, 75.7873),
    'Lucknow': (26.8467, 80.9462)
}