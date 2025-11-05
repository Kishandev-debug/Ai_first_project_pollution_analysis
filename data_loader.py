import pandas as pd
import numpy as np
from config import Config, CITY_COORDINATES
import os

class DataLoader:
    def __init__(self):
        self.config = Config()
        
    def load_air_quality_data(self, sample_size=10000):
        """
        Load air quality data - replace this with actual CSV loading
        """
        try:
            # If you have actual CSV files, use:
            # return pd.read_csv(self.config.AIR_QUALITY_DATA_PATH)
            
            # For demonstration, generating sample data
            return self._generate_sample_air_quality_data(sample_size)
        except FileNotFoundError:
            print("Air quality data file not found. Generating sample data...")
            return self._generate_sample_air_quality_data(sample_size)
    
    def load_court_cases_data(self, sample_size=500):
        """
        Load court cases data - replace this with actual CSV loading
        """
        try:
            # If you have actual CSV files, use:
            # return pd.read_csv(self.config.COURT_CASES_DATA_PATH)
            
            # For demonstration, generating sample data
            return self._generate_sample_court_cases_data(sample_size)
        except FileNotFoundError:
            print("Court cases data file not found. Generating sample data...")
            return self._generate_sample_court_cases_data(sample_size)
    
    def _generate_sample_air_quality_data(self, n_samples):
        """Generate sample air quality data"""
        np.random.seed(self.config.RANDOM_STATE)
        
        cities = list(CITY_COORDINATES.keys())
        
        data = {
            'city': np.random.choice(cities, n_samples),
            'date': pd.date_range('2020-01-01', periods=n_samples, freq='D'),
            'pm2_5': np.random.lognormal(3, 1, n_samples),
            'pm10': np.random.lognormal(3.5, 1, n_samples),
            'no2': np.random.lognormal(2.5, 0.8, n_samples),
            'so2': np.random.lognormal(1.5, 0.7, n_samples),
            'co': np.random.lognormal(1, 0.5, n_samples),
            'o3': np.random.lognormal(2, 0.6, n_samples),
            'income_level': np.random.choice(['Low', 'Medium', 'High'], n_samples, p=[0.6, 0.3, 0.1]),
            'population_density': np.random.lognormal(8, 1.5, n_samples)
        }
        
        df = pd.DataFrame(data)
        
        # Add coordinates
        df['latitude'] = df['city'].map({city: coords[0] for city, coords in CITY_COORDINATES.items()})
        df['longitude'] = df['city'].map({city: coords[1] for city, coords in CITY_COORDINATES.items()})
        
        # Add realistic patterns
        df.loc[df['city'] == 'Delhi', 'pm2_5'] *= 1.8
        df.loc[df['city'] == 'Mumbai', 'pm2_5'] *= 1.5
        df.loc[df['income_level'] == 'Low', 'pm2_5'] *= 1.3
        
        return df
    
    def _generate_sample_court_cases_data(self, n_cases):
        """Generate sample court cases data"""
        np.random.seed(self.config.RANDOM_STATE)
        
        data = {
            'case_id': range(1, n_cases + 1),
            'court': np.random.choice(self.config.COURTS, n_cases),
            'case_type': np.random.choice(self.config.CASE_TYPES, n_cases, 
                                        p=[0.3, 0.2, 0.1, 0.1, 0.2, 0.1]),
            'filing_year': np.random.randint(2010, 2023, n_cases),
            'disposal_year': np.random.randint(2011, 2024, n_cases),
            'petitioner_type': np.random.choice(['NGO', 'Individual', 'Government', 'Corporate'], n_cases),
            'respondent_type': np.random.choice(['Government', 'Corporate', 'Individual', 'Multiple'], n_cases),
            'judgment': np.random.choice(['Allowed', 'Dismissed', 'Partially Allowed'], n_cases, p=[0.4, 0.4, 0.2]),
            'environmental_impact_score': np.random.randint(1, 11, n_cases),
            'case_duration_days': np.random.lognormal(5, 1, n_cases),
            'case_text': ['Environmental case regarding ' + ct for ct in np.random.choice(self.config.CASE_TYPES, n_cases)]
        }
        
        df = pd.DataFrame(data)
        df['case_duration_days'] = df['case_duration_days'].astype(int)
        
        # Add realistic patterns
        df.loc[df['case_type'] == 'Air Pollution', 'environmental_impact_score'] += 2
        df.loc[df['petitioner_type'] == 'NGO', 'judgment'] = np.random.choice(
            ['Allowed', 'Dismissed', 'Partially Allowed'], 
            sum(df['petitioner_type'] == 'NGO'), 
            p=[0.6, 0.2, 0.2]
        )
        
        return df

# Example usage
if __name__ == "__main__":
    loader = DataLoader()
    air_data = loader.load_air_quality_data(1000)
    court_data = loader.load_court_cases_data(200)
    print("Air data shape:", air_data.shape)
    print("Court data shape:", court_data.shape)