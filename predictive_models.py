import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import mean_squared_error, accuracy_score, classification_report, r2_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import seaborn as sns
from config import Config

class PredictiveModels:
    def __init__(self, pollution_data, court_data):
        self.pollution_data = pollution_data
        self.court_data = court_data
        self.config = Config()
        self.setup_plotting()
        
    def setup_plotting(self):
        """Setup plotting style"""
        plt.style.use(self.config.PLOT_STYLE)
        sns.set_palette(self.config.COLOR_PALETTE)
    
    def predict_pollution_levels(self):
        """Predict pollution levels using machine learning"""
        print("=== POLLUTION LEVEL PREDICTION ===")
        
        # Prepare features for pollution prediction
        pollution_features = self.pollution_data[[
            'latitude', 'longitude', 'population_density', 'income_level'
        ]].copy()
        
        # Encode categorical variables
        pollution_features = pd.get_dummies(pollution_features, columns=['income_level'])
        pollution_target = self.pollution_data['pm2_5']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            pollution_features, pollution_target, 
            test_size=self.config.TEST_SIZE, 
            random_state=self.config.RANDOM_STATE
        )
        
        # Train model
        model = RandomForestRegressor(n_estimators=100, random_state=self.config.RANDOM_STATE)
        model.fit(X_train, y_train)
        
        # Predictions
        y_pred = model.predict(X_test)
        
        # Evaluation
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = r2_score(y_test, y_pred)
        
        print(f"Pollution Prediction Results:")
        print(f"RMSE: {rmse:.2f}")
        print(f"R² Score: {r2:.3f}")
        
        # Feature importance
        feature_importance = pd.DataFrame({
            'feature': pollution_features.columns,
            'importance': model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        print("\nTop features for pollution prediction:")
        print(feature_importance.head(10))
        
        # Visualization
        self._plot_pollution_predictions(y_test, y_pred, feature_importance)
        
        return model, rmse, r2, feature_importance
    
    def _plot_pollution_predictions(self, y_test, y_pred, feature_importance):
        """Plot pollution prediction results"""
        fig, axes = plt.subplots(1, 2, figsize=(15, 6))
        
        # 1. Actual vs Predicted
        axes[0].scatter(y_test, y_pred, alpha=0.6)
        axes[0].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
        axes[0].set_xlabel('Actual PM2.5')
        axes[0].set_ylabel('Predicted PM2.5')
        axes[0].set_title('Actual vs Predicted PM2.5 Levels')
        axes[0].grid(True, alpha=0.3)
        
        # 2. Feature importance
        top_features = feature_importance.head(8)
        sns.barplot(x='importance', y='feature', data=top_features, ax=axes[1])
        axes[1].set_title('Feature Importance for Pollution Prediction')
        axes[1].set_xlabel('Importance')
        
        plt.tight_layout()
        plt.show()
    
    def predict_court_outcomes(self):
        """Predict court case outcomes using machine learning"""
        print("\n=== COURT OUTCOME PREDICTION ===")
        
        # Prepare features for court outcome prediction
        court_features = self.court_data[[
            'case_type', 'petitioner_type', 'respondent_type', 
            'environmental_impact_score', 'filing_year'
        ]].copy()
        
        # Encode categorical variables
        court_features = pd.get_dummies(court_features, 
                                      columns=['case_type', 'petitioner_type', 'respondent_type'])
        court_target = (self.court_data['judgment'] == 'Allowed').astype(int)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            court_features, court_target, 
            test_size=self.config.TEST_SIZE, 
            random_state=self.config.RANDOM_STATE
        )
        
        # Train model
        model = RandomForestClassifier(n_estimators=100, random_state=self.config.RANDOM_STATE)
        model.fit(X_train, y_train)
        
        # Predictions
        y_pred = model.predict(X_test)
        y_pred_proba = model.predict_proba(X_test)[:, 1]
        
        # Evaluation
        accuracy = accuracy_score(y_test, y_pred)
        
        print(f"Court Outcome Prediction Results:")
        print(f"Accuracy: {accuracy:.3f}")
        print(f"Success Rate in Test Set: {y_test.mean():.3f}")
        
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred, target_names=['Dismissed', 'Allowed']))
        
        # Feature importance
        feature_importance = pd.DataFrame({
            'feature': court_features.columns,
            'importance': model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        print("\nTop features for court outcome prediction:")
        print(feature_importance.head(10))
        
        # Visualization
        self._plot_court_predictions(y_test, y_pred_proba, feature_importance)
        
        return model, accuracy, feature_importance
    
    def _plot_court_predictions(self, y_test, y_pred_proba, feature_importance):
        """Plot court prediction results"""
        from sklearn.metrics import roc_curve, auc, confusion_matrix
        
        fig, axes = plt.subplots(1, 3, figsize=(18, 5))
        
        # 1. ROC Curve
        fpr, tpr, _ = roc_curve(y_test, y_pred_proba)
        roc_auc = auc(fpr, tpr)
        
        axes[0].plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC curve (AUC = {roc_auc:.2f})')
        axes[0].plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
        axes[0].set_xlim([0.0, 1.0])
        axes[0].set_ylim([0.0, 1.05])
        axes[0].set_xlabel('False Positive Rate')
        axes[0].set_ylabel('True Positive Rate')
        axes[0].set_title('ROC Curve - Court Outcome Prediction')
        axes[0].legend(loc="lower right")
        axes[0].grid(True, alpha=0.3)
        
        # 2. Confusion Matrix
        cm = confusion_matrix(y_test, (y_pred_proba > 0.5).astype(int))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=axes[1],
                   xticklabels=['Dismissed', 'Allowed'],
                   yticklabels=['Dismissed', 'Allowed'])
        axes[1].set_title('Confusion Matrix')
        axes[1].set_xlabel('Predicted')
        axes[1].set_ylabel('Actual')
        
        # 3. Feature Importance
        top_features = feature_importance.head(8)
        sns.barplot(x='importance', y='feature', data=top_features, ax=axes[2])
        axes[2].set_title('Feature Importance for Court Outcome Prediction')
        axes[2].set_xlabel('Importance')
        
        plt.tight_layout()
        plt.show()
    
    def cluster_analysis(self):
        """Perform clustering analysis on integrated data"""
        print("\n=== CLUSTERING ANALYSIS ===")
        
        from integrated_analysis import IntegratedAnalysis
        
        # Integrate datasets
        integrator = IntegratedAnalysis(self.pollution_data, self.court_data)
        merged_data = integrator.integrate_datasets()
        
        # Prepare data for clustering
        cluster_features = merged_data[['pm2_5', 'total_cases', 'success_rate', 'low_income_ratio']]
        
        # Standardize features
        scaler = StandardScaler()
        features_scaled = scaler.fit_transform(cluster_features)
        
        # Perform K-means clustering
        kmeans = KMeans(n_clusters=3, random_state=self.config.RANDOM_STATE)
        clusters = kmeans.fit_predict(features_scaled)
        
        merged_data['cluster'] = clusters
        
        # Analyze clusters
        cluster_analysis = merged_data.groupby('cluster').agg({
            'pm2_5': 'mean',
            'total_cases': 'mean',
            'success_rate': 'mean',
            'low_income_ratio': 'mean',
            'city': 'count'
        }).round(3)
        
        print("Cluster Analysis:")
        print(cluster_analysis)
        
        # Visualization
        self._plot_clusters(merged_data, cluster_features.columns)
        
        return merged_data, cluster_analysis
    
    def _plot_clusters(self, data, feature_names):
        """Plot clustering results"""
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        
        # 1. Pollution vs Cases by cluster
        scatter = axes[0, 0].scatter(data['pm2_5'], data['total_cases'], c=data['cluster'], 
                                    cmap='viridis', s=100, alpha=0.7)
        for i, row in data.iterrows():
            axes[0, 0].annotate(row['city'], (row['pm2_5'], row['total_cases']), 
                               xytext=(5, 5), textcoords='offset points', fontsize=8)
        axes[0, 0].set_xlabel('PM2.5 (μg/m³)')
        axes[0, 0].set_ylabel('Number of Cases')
        axes[0, 0].set_title('Pollution vs Cases by Cluster')
        plt.colorbar(scatter, ax=axes[0, 0])
        
        # 2. Success rate vs Income ratio by cluster
        scatter = axes[0, 1].scatter(data['success_rate'] * 100, data['low_income_ratio'] * 100, 
                                    c=data['cluster'], cmap='viridis', s=100, alpha=0.7)
        for i, row in data.iterrows():
            axes[0, 1].annotate(row['city'], (row['success_rate'] * 100, row['low_income_ratio'] * 100), 
                               xytext=(5, 5), textcoords='offset points', fontsize=8)
        axes[0, 1].set_xlabel('Success Rate (%)')
        axes[0, 1].set_ylabel('Low Income Ratio (%)')
        axes[0, 1].set_title('Judicial Success vs Economic Profile by Cluster')
        plt.colorbar(scatter, ax=axes[0, 1])
        
        # 3. Cluster profiles
        cluster_means = data.groupby('cluster')[['pm2_5', 'total_cases', 'success_rate', 'low_income_ratio']].mean()
        cluster_means.plot(kind='bar', ax=axes[1, 0])
        axes[1, 0].set_title('Average Metrics by Cluster')
        axes[1, 0].set_xticklabels([f'Cluster {i}' for i in cluster_means.index], rotation=45)
        axes[1, 0].legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        
        # 4. Cities in each cluster
        cluster_cities = data.groupby('cluster')['city'].apply(list)
        axes[1, 1].axis('off')
        axes[1, 1].text(0.1, 0.9, 'Cities by Cluster:', fontsize=12, fontweight='bold')
        y_pos = 0.8
        for cluster, cities in cluster_cities.items():
            axes[1, 1].text(0.1, y_pos, f'Cluster {cluster}: {", ".join(cities)}', fontsize=10)
            y_pos -= 0.1
        
        plt.tight_layout()
        plt.show()
    
    def run_all_models(self):
        """Run all predictive models"""
        print("RUNNING ALL PREDICTIVE MODELS")
        print("="*50)
        
        # 1. Pollution prediction
        pollution_model, pollution_rmse, pollution_r2, poll_features = self.predict_pollution_levels()
        
        # 2. Court outcome prediction
        court_model, court_accuracy, court_features = self.predict_court_outcomes()
        
        # 3. Clustering analysis
        clustered_data, cluster_analysis = self.cluster_analysis()
        
        # Summary
        print("\n" + "="*50)
        print("PREDICTIVE MODELING SUMMARY")
        print("="*50)
        print(f"Pollution Prediction - RMSE: {pollution_rmse:.2f}, R²: {pollution_r2:.3f}")
        print(f"Court Outcome Prediction - Accuracy: {court_accuracy:.3f}")
        print(f"Clustering - {len(cluster_analysis)} distinct patterns identified")
        
        return {
            'pollution_model': pollution_model,
            'court_model': court_model,
            'pollution_metrics': {'rmse': pollution_rmse, 'r2': pollution_r2},
            'court_metrics': {'accuracy': court_accuracy},
            'clustered_data': clustered_data,
            'cluster_analysis': cluster_analysis
        }

# Example usage
if __name__ == "__main__":
    from data_loader import DataLoader
    
    # Load data
    loader = DataLoader()
    pollution_data = loader.load_air_quality_data(5000)
    court_data = loader.load_court_cases_data(300)
    
    # Run predictive models
    predictor = PredictiveModels(pollution_data, court_data)
    results = predictor.run_all_models()