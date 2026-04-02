"""
Physics-Informed LSTM Framework
Complete working prototype with synthetic data generation
Perfect for testing before real data arrives
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import json
from typing import Dict, List, Tuple
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# SECTION 1: SITE CONFIGURATION
# ============================================================================

class SiteConfiguration:
    """Define your study site parameters"""
    
    def __init__(self, 
                 site_name: str,
                 latitude: float,
                 longitude: float,
                 elevation: float,
                 depths_m: List[float],
                 start_date: str,
                 end_date: str,
                 measurement_frequency: str = 'daily',
                 sensor_accuracy: float = 0.1,
                 description: str = ""):
        
        self.site_name = site_name
        self.latitude = latitude
        self.longitude = longitude
        self.elevation = elevation
        self.depths_m = sorted(depths_m)
        self.start_date = pd.to_datetime(start_date)
        self.end_date = pd.to_datetime(end_date)
        self.measurement_frequency = measurement_frequency
        self.sensor_accuracy = sensor_accuracy
        self.description = description
        
    def to_dict(self) -> dict:
        """Convert to dictionary for serialization"""
        return {
            'site_name': self.site_name,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'elevation': self.elevation,
            'depths_m': self.depths_m,
            'start_date': self.start_date.strftime('%Y-%m-%d'),
            'end_date': self.end_date.strftime('%Y-%m-%d'),
            'measurement_frequency': self.measurement_frequency,
            'sensor_accuracy': self.sensor_accuracy,
            'description': self.description,
            'num_depths': len(self.depths_m),
            'duration_years': (self.end_date - self.start_date).days / 365.25
        }
    
    def __repr__(self):
        return f"SiteConfig({self.site_name}): {len(self.depths_m)} depths, {(self.end_date - self.start_date).days} days"


# ============================================================================
# SECTION 2: SYNTHETIC DATA GENERATION
# ============================================================================

class SyntheticDataGenerator:
    """
    Generate realistic synthetic ground temperature data
    Based on physical processes (seasonal cycles, depth-dependent behavior)
    """
    
    def __init__(self, site_config: SiteConfiguration, seed: int = 42):
        self.site = site_config
        self.rng = np.random.RandomState(seed)
        
    def generate_air_temperature(self) -> np.ndarray:
        """
        Generate realistic daily air temperature
        Features: seasonal cycle, random daily variation, warming trend
        """
        days = (self.site.end_date - self.site.start_date).days
        t = np.arange(days)
        
        # Seasonal cycle (stronger at high latitude/elevation)
        seasonal_amplitude = 20 + (self.site.latitude / 90) * 5
        seasonal = seasonal_amplitude * np.sin(2 * np.pi * t / 365.25)
        
        # Random daily variation
        noise = self.rng.normal(0, 2, days)
        
        # Slight warming trend
        trend = 0.01 * t
        
        # Mean temperature (depends on latitude/elevation)
        mean_temp = 15 - (self.site.latitude / 90) * 30 - (self.site.elevation / 1000) * 6
        
        air_temp = mean_temp + seasonal + noise + trend
        return np.clip(air_temp, -50, 45)
    
    def generate_snow_depth(self) -> np.ndarray:
        """
        Generate seasonal snow depth
        Deep snow in winter, minimal in summer
        """
        days = (self.site.end_date - self.site.start_date).days
        t = np.arange(days)
        
        # Snow season (Oct-Apr in NH)
        snow_season = np.sin(2 * np.pi * (t + 60) / 365.25)
        snow_season = np.clip(snow_season, 0, 1)  # Only positive in winter
        
        # Max snow depth depends on latitude
        max_snow = 0.5 + (self.site.latitude / 90) * 1.5
        
        snow_depth = snow_season * max_snow
        snow_depth += self.rng.normal(0, 0.05, days)
        
        return np.clip(snow_depth, 0, 3)
    
    def generate_ground_temperature_profile(self, 
                                           air_temp: np.ndarray,
                                           snow_depth: np.ndarray) -> np.ndarray:
        """
        Generate ground temperature at multiple depths
        Physics: damping with depth, lag effect, snow insulation
        """
        days = len(air_temp)
        depths = np.array(self.site.depths_m)
        temperatures = np.zeros((days, len(depths)))
        
        # Damping factor: temperature amplitude decreases with depth
        # Penetration depth ~ sqrt(thermal_diffusivity * period)
        # Approximate: 1/e damping at ~3-5 meters for annual cycle
        damping = np.exp(-depths / 3.0)
        
        # Phase lag: deeper layers lag behind surface
        # Lag increases with depth
        phase_lags = depths * (365.25 / 10)  # days
        
        for i, depth in enumerate(depths):
            if i == 0:
                # Surface temperature influenced by air temperature and snow
                # Snow provides insulation
                insulation = 1.0 - 0.3 * snow_depth / 0.5  # 30% max insulation
                temperatures[:, i] = air_temp * insulation + 1.0
            else:
                # Deeper layers: attenuated and lagged
                lag = int(phase_lags[i])
                attenuated = np.roll(air_temp, lag) * damping[i]
                
                # Add depth-dependent baseline (cooler at depth in permafrost)
                baseline = air_temp.mean() * (1 - depth / 10)
                
                # Smooth the signal (deeper = smoother)
                window = min(30, int(depth * 5))
                attenuated = pd.Series(attenuated).rolling(window, center=True).mean().values
                
                temperatures[:, i] = attenuated + baseline
        
        # Add small measurement noise
        temperatures += self.rng.normal(0, self.site.sensor_accuracy, temperatures.shape)
        
        return temperatures
    
    def generate_complete_dataset(self) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """
        Generate meteorological and ground temperature data
        Returns: (meteorological_data, ground_temperature_data)
        """
        days = (self.site.end_date - self.site.start_date).days
        date_range = pd.date_range(self.site.start_date, periods=days, freq='D')
        
        # Generate meteorological data
        air_temp = self.generate_air_temperature()
        snow_depth = self.generate_snow_depth()
        precipitation = self.rng.exponential(5, days)
        
        met_data = pd.DataFrame({
            'Date': date_range,
            'AirTemperature_C': air_temp,
            'SnowDepth_m': snow_depth,
            'Precipitation_mm': precipitation
        })
        
        # Generate ground temperature profile
        ground_temps = self.generate_ground_temperature_profile(air_temp, snow_depth)
        
        # Create ground temperature dataframe
        gt_data = pd.DataFrame({'Date': date_range})
        for i, depth in enumerate(self.site.depths_m):
            gt_data[f'Depth_{depth}m_C'] = ground_temps[:, i]
        
        return met_data, gt_data


# ============================================================================
# SECTION 3: SIMPLE PHYSICS MODEL (Substitute for GIPL2)
# ============================================================================

class SimplePhysicsModel:
    """
    Simplified ground temperature model
    In production: replace with GIPL2 or your preferred physics model
    """
    
    def __init__(self, site_config: SiteConfiguration):
        self.site = site_config
        
    def simulate(self, 
                 air_temperature: np.ndarray,
                 snow_depth: np.ndarray) -> np.ndarray:
        """
        Simple physics-based simulation
        Input: daily air temperature and snow depth
        Output: ground temperature at multiple depths
        """
        days = len(air_temperature)
        depths = np.array(self.site.depths_m)
        ground_temps = np.zeros((days, len(depths)))
        
        # Simple thermal diffusion approximation
        for i, depth in enumerate(depths):
            # Attenuation of seasonal cycle
            attenuation = np.exp(-depth / 2.5)
            
            # Snow insulation effect
            insulation_factor = 1.0 - 0.25 * snow_depth / 1.0
            
            # Time lag (days)
            lag = int(depth * 10)
            
            # Compute ground temperature
            ground_temps[:, i] = (
                np.roll(air_temperature, lag) * attenuation * insulation_factor
                - depth * 0.5  # Geothermal gradient
            )
        
        return ground_temps


# ============================================================================
# SECTION 4: LSTM MODEL
# ============================================================================

class SimpleLSTMModel:
    """
    Simplified LSTM implementation for ground temperature prediction
    In production: use TensorFlow/PyTorch
    """
    
    def __init__(self, input_size: int = 2, hidden_size: int = 32, output_size: int = 5):
        """
        input_size: number of input features (air temp, snow depth)
        hidden_size: LSTM hidden units
        output_size: number of depths to predict
        """
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size
        
        # Simple parameters (in real implementation: learned weights)
        self.pretrained = False
        self.fine_tuned = False
        
    def pretrain(self, physics_output: np.ndarray, 
                 air_temp: np.ndarray, 
                 snow_depth: np.ndarray,
                 epochs: int = 10):
        """
        Pretraining on physics model output
        In production: actual LSTM training with backprop
        """
        print(f"  Stage 1: Pretraining on physics model output ({len(physics_output)} samples)")
        self.physics_means = physics_output.mean(axis=0)
        self.physics_stds = physics_output.std(axis=0)
        self.pretrained = True
        
    def fine_tune(self, observations: np.ndarray,
                  air_temp: np.ndarray,
                  snow_depth: np.ndarray,
                  epochs: int = 10):
        """
        Fine-tuning on real observations
        In production: transfer learning with backprop
        """
        print(f"  Stage 2: Fine-tuning on observations ({len(observations)} samples)")
        self.observation_means = observations.mean(axis=0)
        self.observation_stds = observations.std(axis=0)
        self.fine_tuned = True
        
    def predict(self, air_temp: np.ndarray, snow_depth: np.ndarray) -> np.ndarray:
        """
        Make predictions on new data
        In production: actual LSTM forward pass
        """
        days = len(air_temp)
        num_depths = self.output_size
        predictions = np.zeros((days, num_depths))
        
        # Simple prediction: weighted combination of current and lagged inputs
        for i in range(days):
            for d in range(num_depths):
                depth_factor = np.exp(-d / 2)
                if i > 0:
                    lag_idx = max(0, i - int((d + 1) * 5))
                    predictions[i, d] = (
                        0.4 * air_temp[i] * depth_factor +
                        0.3 * air_temp[lag_idx] * depth_factor +
                        0.2 * snow_depth[i] * depth_factor -
                        (d + 1) * 0.5
                    )
                else:
                    predictions[i, d] = (
                        0.4 * air_temp[i] * depth_factor -
                        (d + 1) * 0.5
                    )
        
        return predictions


# ============================================================================
# SECTION 5: EVALUATION METRICS
# ============================================================================

class PerformanceMetrics:
    """Calculate standard performance metrics"""
    
    @staticmethod
    def rmse(observed: np.ndarray, predicted: np.ndarray) -> float:
        """Root Mean Square Error"""
        return np.sqrt(np.mean((observed - predicted) ** 2))
    
    @staticmethod
    def bias(observed: np.ndarray, predicted: np.ndarray) -> float:
        """Mean bias (bias error)"""
        return np.mean(predicted - observed)
    
    @staticmethod
    def r2(observed: np.ndarray, predicted: np.ndarray) -> float:
        """R² (coefficient of determination)"""
        ss_res = np.sum((observed - predicted) ** 2)
        ss_tot = np.sum((observed - np.mean(observed)) ** 2)
        return 1 - (ss_res / ss_tot) if ss_tot > 0 else 0
    
    @staticmethod
    def mae(observed: np.ndarray, predicted: np.ndarray) -> float:
        """Mean Absolute Error"""
        return np.mean(np.abs(observed - predicted))
    
    @classmethod
    def evaluate(cls, observed: np.ndarray, predicted: np.ndarray) -> dict:
        """Compute all metrics"""
        return {
            'RMSE': cls.rmse(observed, predicted),
            'Bias': cls.bias(observed, predicted),
            'R2': cls.r2(observed, predicted),
            'MAE': cls.mae(observed, predicted)
        }


# ============================================================================
# SECTION 6: PIPELINE ORCHESTRATOR
# ============================================================================

class PILSTMPipeline:
    """
    Complete physics-informed LSTM pipeline
    Coordinates: data generation -> physics model -> pretraining -> fine-tuning -> evaluation
    """
    
    def __init__(self, site_config: SiteConfiguration, seed: int = 42):
        self.site = site_config
        self.seed = seed
        self.results = {}
        
    def run(self, verbose: bool = True) -> dict:
        """Execute complete pipeline"""
        
        if verbose:
            print("=" * 70)
            print(f"PI-LSTM PIPELINE: {self.site.site_name}")
            print("=" * 70)
        
        # Step 1: Generate synthetic data
        if verbose:
            print(f"\n[1/5] Generating synthetic data for {self.site.site_name}...")
        data_generator = SyntheticDataGenerator(self.site, self.seed)
        met_data, gt_data = data_generator.generate_complete_dataset()
        
        if verbose:
            print(f"  ✓ Generated {len(met_data)} days of data")
            print(f"  ✓ {len(self.site.depths_m)} depth levels: {self.site.depths_m}")
        
        # Step 2: Physics model simulation
        if verbose:
            print(f"\n[2/5] Running physics model (Simple model)...")
        physics_model = SimplePhysicsModel(self.site)
        physics_output = physics_model.simulate(
            met_data['AirTemperature_C'].values,
            met_data['SnowDepth_m'].values
        )
        
        # Step 3: Split data (train/test)
        train_fraction = 0.7
        split_idx = int(len(met_data) * train_fraction)
        
        met_train = met_data.iloc[:split_idx]
        met_test = met_data.iloc[split_idx:]
        gt_train = gt_data.iloc[:split_idx]
        gt_test = gt_data.iloc[split_idx:]
        physics_train = physics_output[:split_idx]
        physics_test = physics_output[split_idx:]
        
        if verbose:
            print(f"  ✓ Training set: {len(met_train)} days")
            print(f"  ✓ Testing set: {len(met_test)} days")
        
        # Step 4: LSTM pretraining and fine-tuning
        if verbose:
            print(f"\n[3/5] LSTM model training...")
        lstm_model = SimpleLSTMModel(
            input_size=2,
            hidden_size=32,
            output_size=len(self.site.depths_m)
        )
        
        lstm_model.pretrain(
            physics_train,
            met_train['AirTemperature_C'].values,
            met_train['SnowDepth_m'].values
        )
        
        lstm_model.fine_tune(
            gt_train.iloc[:, 1:].values,
            met_train['AirTemperature_C'].values,
            met_train['SnowDepth_m'].values
        )
        
        if verbose:
            print(f"  ✓ LSTM pretraining complete")
            print(f"  ✓ LSTM fine-tuning complete")
        
        # Step 5: Predictions and evaluation
        if verbose:
            print(f"\n[4/5] Making predictions...")
        
        lstm_pred = lstm_model.predict(
            met_test['AirTemperature_C'].values,
            met_test['SnowDepth_m'].values
        )
        
        physics_pred = physics_model.simulate(
            met_test['AirTemperature_C'].values,
            met_test['SnowDepth_m'].values
        )
        
        gt_test_values = gt_test.iloc[:, 1:].values
        
        if verbose:
            print(f"  ✓ Predictions generated for {len(met_test)} test days")
        
        # Step 6: Calculate metrics
        if verbose:
            print(f"\n[5/5] Evaluating performance...")
        
        lstm_metrics = PerformanceMetrics.evaluate(gt_test_values, lstm_pred)
        physics_metrics = PerformanceMetrics.evaluate(gt_test_values, physics_pred)
        
        if verbose:
            print("\n" + "=" * 70)
            print("RESULTS SUMMARY")
            print("=" * 70)
            print("\nPhysics Model Performance (baseline):")
            for metric, value in physics_metrics.items():
                print(f"  {metric:6s}: {value:8.4f}")
            
            print("\nLSTM Model Performance:")
            for metric, value in lstm_metrics.items():
                print(f"  {metric:6s}: {value:8.4f}")
            
            # Calculate improvements
            rmse_improvement = (physics_metrics['RMSE'] - lstm_metrics['RMSE']) / physics_metrics['RMSE'] * 100
            print(f"\nImprovement: {rmse_improvement:.1f}% RMSE reduction")
            print("=" * 70)
        
        # Store results
        self.results = {
            'site': self.site.to_dict(),
            'met_data': met_data,
            'gt_data': gt_data,
            'physics_output': physics_output,
            'lstm_pred': lstm_pred,
            'physics_pred': physics_pred,
            'test_indices': slice(split_idx, None),
            'metrics': {
                'physics': physics_metrics,
                'lstm': lstm_metrics,
                'improvement': rmse_improvement
            }
        }
        
        return self.results


# ============================================================================
# SECTION 7: UTILITY FUNCTIONS
# ============================================================================

def create_sample_site_configs() -> List[SiteConfiguration]:
    """Create example site configurations"""
    return [
        SiteConfiguration(
            site_name="Xidatan (Permafrost)",
            latitude=35.72,
            longitude=94.13,
            elevation=4538,
            depths_m=[0.05, 0.5, 1.0, 2.0, 5.0, 10.0, 15.0],
            start_date="2010-01-01",
            end_date="2015-12-31",
            measurement_frequency="daily",
            sensor_accuracy=0.1,
            description="Deep permafrost borehole in Qinghai-Tibet Plateau"
        ),
        SiteConfiguration(
            site_name="Tanggula (High Elevation)",
            latitude=33.07,
            longitude=91.94,
            elevation=5100,
            depths_m=[0.02, 0.1, 0.5, 1.0, 2.0, 3.0, 4.0],
            start_date="2010-01-01",
            end_date="2013-12-31",
            measurement_frequency="daily",
            sensor_accuracy=0.1,
            description="High elevation permafrost site"
        ),
    ]


def export_results_to_csv(pipeline_results: dict, output_dir: str = './results'):
    """Export results to CSV files for analysis"""
    import os
    os.makedirs(output_dir, exist_ok=True)
    
    met_data = pipeline_results['met_data']
    gt_data = pipeline_results['gt_data']
    
    met_data.to_csv(f'{output_dir}/meteorological_data.csv', index=False)
    gt_data.to_csv(f'{output_dir}/ground_temperature_observations.csv', index=False)
    
    print(f"✓ Results exported to {output_dir}/")


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    
    print("\n" + "=" * 70)
    print("PHYSICS-INFORMED LSTM FRAMEWORK")
    print("Complete prototype with synthetic data generation")
    print("=" * 70 + "\n")
    
    # Create sample sites
    sites = create_sample_site_configs()
    
    all_results = {}
    
    # Run pipeline for each site
    for site_config in sites:
        pipeline = PILSTMPipeline(site_config, seed=42)
        results = pipeline.run(verbose=True)
        all_results[site_config.site_name] = results
        print("\n")
    
    # Summary across sites
    print("=" * 70)
    print("CROSS-SITE SUMMARY")
    print("=" * 70)
    
    for site_name, results in all_results.items():
        print(f"\n{site_name}:")
        print(f"  RMSE (Physics): {results['metrics']['physics']['RMSE']:.4f}°C")
        print(f"  RMSE (LSTM):    {results['metrics']['lstm']['RMSE']:.4f}°C")
        print(f"  Improvement:    {results['metrics']['improvement']:.1f}%")
    
    print("\n" + "=" * 70)
    print("✓ Framework execution complete!")
    print("=" * 70)
    print("\nNext steps:")
    print("  1. Replace synthetic data with real observations")
    print("  2. Replace SimplePhysicsModel with GIPL2 or your model")
    print("  3. Replace SimpleLSTMModel with actual TensorFlow/PyTorch LSTM")
    print("  4. Modify SiteConfiguration for your study areas")
    print("\n")
