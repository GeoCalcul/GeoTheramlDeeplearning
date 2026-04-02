# EXECUTIVE SUMMARY: What to Send Me (In Order)

---

## **DELIVERY 1: OVERVIEW (Send First)**
### Timeline: Week 1

Send me **ONE EMAIL** or document with:

### A. Your Research Problem (1 paragraph)
```
Example:
"I'm working on predicting soil moisture in the Ganges River Basin 
using a physics-informed LSTM. The challenge is that traditional 
physical models like CLM4 have high bias (~2 cm error), and pure 
machine learning struggles with limited training data (only 15 
observation wells). I want to combine CLM4 output (pretraining) with 
well observations (fine-tuning) to improve both accuracy and 
generalization to ungauged regions."
```

### B. Your Domain (bullet points)
- What are you predicting? (ground temperature, soil moisture, permafrost, water level, etc.)
- Where? (geographic region)
- Study period? (2010-2020?)
- Scale? (point-based, gridded, multiple sites?)

### C. Literature Review Links or List
- 10-15 key papers you'll cite
- Share as: list of DOIs, PDF links, or formatted references

### D. What Data You Have Available
- How many study sites? (minimum 3, ideally 7+)
- Time period covered? (minimum 3 years, 5+ ideal)
- Data depths or layers? (multiple levels?)
- Data format? (CSV, NetCDF, Excel?)
- Current storage? (local files, cloud drive, data repository?)

### E. Your Physics Model Choice
- Model name (GIPL2, CLM4, Noah-MP, GBEHM, etc.)
- Why this model? (widely used, open source, matches your domain?)
- Do you have access to it? (code link or download URL?)

### F. Your Deep Learning Plan
- LSTM, Transformer, CNN-LSTM, or other?
- Basic justification (why this architecture?)

---

## **DELIVERY 2: DATA FILES (Send Next)**
### Timeline: Weeks 2-3

Create ONE folder structure and send me access (Google Drive, GitHub, Dropbox, or email ZIP):

```
YOUR_PROJECT_DATA/

├── README.txt (describe each subfolder)

├── OBSERVATION_DATA/
│   ├── Site_1_observations.csv
│   │   (Columns: Date | Depth_m | Temperature_C | Soil_Moisture_pct)
│   │   (Example row: 2010-01-01 | 0.5 | -8.3 | 45.2)
│   ├── Site_1_metadata.txt
│   │   (Location: 35.72°N, 94.13°E; Elevation: 4538m;
│   │    Sensors: Thermistor ±0.1°C; Period: 2010-2014;
│   │    Depths: 0.5m, 1m, 2m, 5m, 10m, 15m, 20m, 30m)
│   ├── Site_2_observations.csv
│   ├── Site_2_metadata.txt
│   ├── Site_3_observations.csv
│   ├── Site_3_metadata.txt
│   ... (repeat for all 3-7 sites)
│
├── METEOROLOGICAL_DATA/
│   ├── Daily_Air_Temperature_2003-2019.csv
│   │   (Columns: Date | Temperature_C | Data_Source | Quality_Flag)
│   ├── Daily_Precipitation_2003-2019.csv
│   ├── Daily_Snow_Depth_2003-2019.nc (NetCDF format OK)
│   ├── README_meteorological.txt (describe data sources & validation)
│
├── PHYSICAL_MODEL_OUTPUT/
│   ├── GIPL2_output_2004-2008_Site1.csv
│   │   (for pretraining the LSTM)
│   └── README_model_output.txt

└── DATA_SUMMARY.txt
    Total observations: 12,500 daily records
    Sites: 7 (Xidatan, Tanggula, Ch01, Ch04, Ch06, QT03, QT05)
    Period: 2004-2018 (14 years)
    Depths measured: 0.05m to 30m
    Data completeness: 95%
    Missing value handling: [describe your method]
```

**Each CSV should have:**
- Header row with units
- ISO date format (YYYY-MM-DD)
- Consistent decimal separator
- No missing data codes (use empty cell or NaN)
- Example:
  ```
  Date,Depth_m,Temperature_C,Soil_Moisture_pct,Data_Quality
  2010-01-01,0.05,-8.3,45.2,Good
  2010-01-01,0.5,-7.9,48.1,Good
  2010-01-02,0.05,-8.7,43.5,Good
  ```

**Metadata file for each site (plain text):**
```
SITE: Xidatan (XDT)
Latitude: 35.72°N
Longitude: 94.13°E
Elevation: 4538 m

Monitoring Period: 2010-2014 (5 years)
Data Frequency: Daily
Data Points: ~1825 days × 39 depths = 71,175 records
Data Completeness: 97%

Measurement Instrument: Thermistor array
Accuracy: ±0.1°C
Installation Error: <0.05°C
Measurement Error: <0.1°C

Soil Properties:
  Texture: Sandy loam
  Organic content: 3.2%
  Saturation: 65%
  
Vegetation: Alpine grass, 40% coverage

Ground Type: Permafrost (active layer ~2m)

Data Source: National Tibetan Plateau Data Center
  https://data.tpdc.ac.cn/dataset/...

Data QA Notes:
  - Sensor replaced 2012-06-15 (no discontinuity observed)
  - 3-day gap in 2011-03-22 to 2011-03-24 (equipment maintenance)
  - No other gaps >24 hours
```

---

## **DELIVERY 3: CODE & MODELS (Send Next)**
### Timeline: Weeks 4-5

Send me a **GitHub repository** (public) with this structure:

```
physics_informed_ml_project/

├── README.md
│   (Quick start: "git clone ... && python train.py")
│   (Requirements: Python 3.8+, TensorFlow 2.10, PyTorch 1.12)
│   (Data: download from [URL] and place in data/ folder)

├── requirements.txt
│   (tensorflow==2.10.0
│    torch==1.12.0
│    numpy==1.23.0
│    pandas==1.4.0
│    scikit-learn==1.1.0)

├── src/
│   ├── __init__.py
│   ├── physical_model.py
│   │   (Load GIPL2 or your physical model)
│   │   (Functions: run_gipl2(), load_output())
│   ├── deep_learning_model.py
│   │   (LSTM architecture definition)
│   │   (Functions: create_lstm(), create_pi_lstm())
│   ├── data_preprocessing.py
│   │   (Load CSVs, normalize, create sequences)
│   │   (Functions: load_data(), create_sequences())
│   ├── train.py
│   │   (Two-stage training: pretraining + fine-tuning)
│   │   (Main function: train_pi_lstm())
│   ├── evaluate.py
│   │   (Calculate RMSE, Bias, R²)
│   │   (Functions: calculate_rmse(), calculate_metrics())
│   ├── visualization.py
│   │   (Create publication-quality figures)
│   │   (Functions: plot_timeseries(), plot_comparison())
│   └── utils.py
│       (Helper functions)

├── configs/
│   ├── model_config.yaml
│   │   (hidden_units: 32
│   │    num_layers: 1
│   │    batch_size: 32
│   │    learning_rate: 0.001)
│   └── training_config.yaml
│       (epochs: 50
│        pretraining_period: 2004-2008
│        validation_split: 0.2)

├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_model_training.ipynb
│   └── 03_results_analysis.ipynb

├── data/
│   ├── sample_input/
│   │   (3-6 months of example data for testing)
│   └── sample_output/
│       (Expected predictions after running train.py)

└── .gitignore
    (*.csv
     *.nc
     __pycache__/
     *.pyc
     .DS_Store)
```

**KEY FILES TO PROVIDE:**

### `train.py` (Template Structure)
```python
import tensorflow as tf
import numpy as np
import pandas as pd
from src.physical_model import run_gipl2
from src.deep_learning_model import create_pi_lstm
from src.data_preprocessing import load_data, create_sequences

# STAGE 1: PRETRAINING with physical model output
print("Stage 1: Pretraining LSTM with GIPL2 output (2004-2008)...")
gipl2_output = run_gipl2(config='configs/model_config.yaml')
lstm_model = create_pi_lstm(architecture='lstm')
lstm_model.fit(gipl2_output, epochs=50, batch_size=32, validation_split=0.2)

# STAGE 2: FINE-TUNING with observations
print("Stage 2: Fine-tuning LSTM with borehole observations...")
obs_data, dates = load_data('data/observations.csv', sites=['XDT', 'TGL'])
sequences = create_sequences(obs_data, lookback=365)
lstm_model.fit(sequences, epochs=50, batch_size=32, validation_split=0.2)

# STAGE 3: PREDICTION & EVALUATION
print("Stage 3: Predicting and evaluating...")
predictions = lstm_model.predict(test_data)
rmse = calculate_rmse(predictions, observations)
print(f"RMSE: {rmse:.3f}°C")

# Save results
np.savetxt('results/predictions.csv', predictions, delimiter=',')
```

### `requirements.txt`
```
tensorflow==2.10.0
torch==1.12.0
numpy==1.23.0
pandas==1.4.0
scikit-learn==1.1.0
matplotlib==3.5.2
seaborn==0.11.2
xarray==2022.6.0
netCDF4==1.6.1
```

---

## **DELIVERY 4: RESULTS & FIGURES (Send Next)**
### Timeline: Weeks 5-6

Send me **ONE FOLDER** with:

```
RESULTS/

├── 01_Performance_Tables/
│   ├── Performance_Summary.xlsx
│   │   (Sheet 1: Experiment 1 - Sampling Frequency
│   │    Sheet 2: Experiment 1 - Sampling Period
│   │    Sheet 3: Experiment 2 - Transferability
│   │    Sheet 4: Experiment 3 - Efficiency
│   │    
│   │    Columns: Model | Site | R2 | RMSE | Bias | R2_StdDev | RMSE_StdDev)
│   │
│   ├── Site_1_Detailed_Metrics.csv
│   │   (Date | Depth | Observed | PI-LSTM_Predicted | LSTM_Predicted | GIPL2_Predicted)
│   │
│   └── Improvement_Summary.txt
│       (Average improvement of PI-LSTM vs LSTM: 27%)
│       (Average improvement of PI-LSTM vs GIPL2: 69%)

├── 02_Figures/
│   ├── Figure_01_Framework_Diagram.pdf (300 dpi, 6"×4")
│   ├── Figure_02_Study_Area_Map.pdf
│   ├── Figure_03_Timeseries_Xidatan_Multiple_Depths.png
│   ├── Figure_04_Performance_by_Scenario_RMSE_Bias.png
│   ├── Figure_05_Transferability_Results.png
│   ├── Figure_06_Longterm_Predictions_5Sites.png
│   ├── Figure_07_Training_Convergence_Efficiency.png
│   └── Captions.txt (1-2 sentence caption for each figure)

├── 03_Raw_Data/
│   ├── Predictions_vs_Observations_XDT.csv
│   ├── Predictions_vs_Observations_TGL.csv
│   └── Statistical_Tests.txt (p-values, significance)

└── README_RESULTS.txt
    Summary of improvements and key findings
```

**Each Figure should:**
- Resolution: 300 dpi (for print publication)
- Format: PDF (vector) or PNG (raster)
- Size: 6 inches wide (matches journal column width)
- Colors: Colorblind-friendly
- Fonts: 10-12 pt, sans-serif
- All axes labeled with units
- Legend present and clear
- Caption: 1-3 sentences explaining key finding

**Example Figure Caption:**
> "Figure 3. Observed vs. simulated ground temperatures at Xidatan (XDT) from 2012-2015. 
> Panels a-c show 0.5 m depth, d-f show 1.4 m depth, and g-i show 15 m depth. Columns show 
> training with 30, 90, and 365 days of observations, respectively. PI-LSTM (red) captures 
> seasonal variations and interannual trends better than LSTM (green) and GIPL2 (blue) when 
> training data are sparse."

---

## **DELIVERY 5: WRITTEN CONTENT (Send Next)**
### Timeline: Week 7

Send me **ONE WORD DOCUMENT** with:

### Section 1: Methods (3-4 pages)
- **2.1 PI-LSTM Framework Overview** 
  - Explain two-stage approach
  - Reference figures
  
- **2.1.1 Physical Model (GIPL2)**
  - List key equations (enthalpy, heat conduction)
  - Parameters and boundary conditions
  
- **2.1.2 Deep Learning Model (LSTM)**
  - Architecture: 1-2 LSTM layers, 32 hidden units
  - Equations for gates (forget, input, output)
  - Input: air temperature, snow depth
  - Output: ground temperature at 39 depths
  
- **2.2 Data Sources**
  - Sites, depths, accuracy
  - Meteorological data with validation stats
  
- **2.3 Experimental Design**
  - Experiment 1: Data scarcity (30, 90, 365 day sampling)
  - Experiment 2: Transferability (spatial, temporal)
  - Experiment 3: Efficiency (convergence speed)

### Section 2: Results (2-3 pages)
- **3.1 Effects of Training Data Scarcity**
  - Report RMSE improvements: 27% (6-56%) vs LSTM, 69% (64-71%) vs GIPL2
  - Include Table 3 with mean ± SD
  - Reference Figure 3 time series
  
- **3.2 Model Transferability**
  - Spatial: 9% (6-14%) improvement vs LSTM, 54% (47-65%) vs GIPL2
  - Temporal: Model performance stable over 5-10 year prediction window
  - Reference Figure 5 and 6
  
- **3.3 Model Efficiency**
  - Training epochs reduced by 70% (67-73%)
  - PI-LSTM converges faster than LSTM
  - Reference Figure 7

### Section 3: Discussion (2-3 pages)
- **Why physics-informed learning works**
  - Soft constraints from physical model improve initialization
  - Reduces overfitting in data-scarce regime
  
- **Comparison to existing methods**
  - How does 27% improvement compare to other ML hybrid approaches?
  - Why better than calibrating GIPL2 alone?
  
- **Limitations**
  - Only tested in one domain (permafrost)
  - Requires both physics model and observations
  - Limited spatial transferability when using only 1-2 meteorological inputs
  
- **Future work**
  - Add vegetation, soil texture as inputs for better spatial transfer
  - Apply to other domains (hydrology, agriculture)
  - Test transformer architectures

### Section 4: References
- 50-70 papers organized by topic
- Standard format (APA, Chicago, IEEE)
- All citations used in text

---

## **DELIVERY 6: FINAL MANUSCRIPT (Send Last)**
### Timeline: Week 8

Send me **ONE COMPLETE PACKAGE**:

1. **Final Manuscript (PDF)**
   - Integrated document with:
     - Abstract (250-300 words)
     - Introduction (3-5 pages)
     - Methods (4-6 pages)
     - Results (5-8 pages)
     - Discussion (3-4 pages)
     - Conclusions (1-2 pages)
     - References
   - All figures and tables embedded
   - Total: 8,000-10,000 words

2. **Supplementary Materials (PDF)**
   - Extended results for all sites (Figs. S1-S7)
   - Additional performance tables
   - Sensitivity analysis
   - Uncertainty quantification details

3. **Data Availability Statement** (text)
   ```
   The 1 km daily air temperature product is available at the 
   University of Maryland (http://glass.umd.edu/Ta_China/). 
   
   The snow depth dataset is available at the National Tibetan 
   Plateau Data Center (https://data.tpdc.ac.cn/).
   
   The in-situ observation dataset is available at [REPOSITORY URL].
   
   The GIPL2 source code is available at 
   GitHub (https://github.com/Elchin/GIPL).
   
   The PI-LSTM code is available at [YOUR GITHUB REPOSITORY URL].
   ```

4. **GitHub Repository**
   - All code
   - Data loading scripts
   - Sample data for testing
   - Complete README

---

## **QUICK CHECKLIST: Before Sending**

### Phase 1 (Week 1)
- [ ] Problem statement written (1 paragraph)
- [ ] Domain info organized
- [ ] 10-15 key papers collected
- [ ] Data availability confirmed
- [ ] Physics model identified

### Phase 2 (Weeks 2-4)
- [ ] All observation data in CSV format
- [ ] Metadata files for each site
- [ ] Meteorological data organized
- [ ] Physical model code working
- [ ] Deep learning code structure ready

### Phase 3 (Weeks 5-6)
- [ ] Performance tables (Excel with mean ± SD)
- [ ] All 3 models compared (Physics, LSTM, PI-LSTM)
- [ ] Multiple sites (3-7 minimum)
- [ ] 7+ publication-quality figures (300 dpi)
- [ ] Raw prediction files exported

### Phase 4 (Week 7)
- [ ] Methods section complete (4-6 pages)
- [ ] Results interpretation written
- [ ] Discussion & limitations addressed
- [ ] 50-70 references collected
- [ ] All figures/tables referenced in text

### Phase 5 (Week 8)
- [ ] Complete manuscript integrated
- [ ] Supplementary figures prepared
- [ ] Data availability URLs confirmed
- [ ] GitHub repo public & documented
- [ ] Spell check & formatting complete

---

## **HOW TO SEND**

### Best Method: Cloud Storage + Email Summary
1. Create folder structure in Google Drive
2. Share drive link with me
3. Send brief email saying "Phase [X] materials ready at: [link]"
4. List what's included in that phase

### Alternative: GitHub Repository
1. Create public repo with all code
2. Add sample data (3-6 months)
3. Complete README with setup instructions
4. Send repo link

### For Written Content
- .DOCX files (Microsoft Word) - easiest for editing
- Or .PDF (if finalized)
- 12pt font, 1.5 spacing, standard margins

---

## **REALISTIC TIMELINE**

| Phase | What You Do | What I Do | Time |
|-------|-----------|----------|------|
| 1 | Organize problem & literature | Understand your domain | 1 week |
| 2 | Collect & format all data | Review data quality | 2-3 weeks |
| 3 | Run experiments, generate results | Check metrics & figures | 1-2 weeks |
| 4 | Write methods, results, discussion | Review & provide feedback | 1 week |
| 5 | Integrate manuscript, finalize | Do final editing & polish | 1 week |
| **Total** | **You drive the science** | **I help with publication** | **4-8 weeks** |

---

**Ready? Start with Phase 1 and send when ready. I'll provide feedback before you move to the next phase.**
