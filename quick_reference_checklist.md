# QUICK REFERENCE: What Data & Materials to Provide

## 🎯 BY CATEGORY (Organized by What I Need)

### **CATEGORY 1: YOUR RESEARCH PROBLEM**
✅ Send me:
- Your research question (what are you predicting?)
- Why physics + ML needed (not just one or the other)
- Your study area/domain
- Target application

📝 Format: Word document or email (1-2 pages)

---

### **CATEGORY 2: PHYSICAL MODEL**
✅ Send me:
- [ ] Name of physical model (GIPL2 equivalent for YOUR domain)
- [ ] Model documentation/paper PDF
- [ ] Model source code or download link
- [ ] Description of model inputs & outputs
- [ ] Example model output (sample data)

📁 Format: 
  - Model code: GitHub link or ZIP file
  - Documentation: PDF of model paper
  - Sample output: CSV or NetCDF file (3-6 months of data)
  - Model description: 1-2 page technical summary

---

### **CATEGORY 3: OBSERVATIONAL DATA (MOST IMPORTANT)**
✅ Send me:
- [ ] In-situ measurements from 3-7+ sites
- [ ] Time series files (CSV format preferred)
- [ ] Site metadata (location, depth, measurement accuracy)
- [ ] Meteorological forcing data (air temp, snow/precip, etc.)

📁 Format for each site:
```
SITE_DATA/
├── Site_1_observations.csv
│   (columns: Date | Depth | Temperature | [Other vars])
├── Site_1_metadata.txt
│   (location, sensor specs, data gaps, etc.)
├── Site_2_observations.csv
├── Site_2_metadata.txt
├── ... (for all 3-7 sites)
└── METEOROLOGICAL_DATA/
    ├── Daily_air_temperature_2003-2019.nc
    ├── Daily_snow_depth_2000-2018.nc
    └── Other_forcing_variables.nc
```

**Data Specifications:**
- Minimum: 3 years per site (5+ years ideal)
- Format: CSV or NetCDF
- Include units and variable descriptions
- Document any missing values or corrections

---

### **CATEGORY 4: DEEP LEARNING MODEL**
✅ Send me:
- [ ] Model architecture description (LSTM, Transformer, etc.)
- [ ] Network specifications (layers, units, activation functions)
- [ ] Input/output definitions
- [ ] Hyperparameter values (learning rate, batch size, etc.)
- [ ] Complete training code

📁 Format:
```
DEEP_LEARNING_MODEL/
├── model_architecture.py
│   (Define LSTM or network in TensorFlow/PyTorch)
├── training_script.py
│   (Training loop with pretraining + fine-tuning)
├── data_preprocessing.py
│   (Load data, normalize, create sequences)
├── evaluation_script.py
│   (Calculate RMSE, Bias, R²)
└── requirements.txt
    (TensorFlow==2.10, PyTorch==1.12, etc.)
```

**Architecture Description Document:**
- Written description of model structure
- Diagram/schematic (even hand-drawn)
- Training strategy explanation
- Loss function definition

---

### **CATEGORY 5: EXPERIMENTAL DESIGN & EXECUTION**
✅ Send me:
- [ ] Detailed experimental plan document
- [ ] All results tables (in Excel or CSV)
- [ ] All results figures (high-res PNG or PDF)
- [ ] Raw metrics for each model, site, scenario

📊 Results Format:
```
RESULTS/
├── Experiment_1_Data_Scarcity/
│   ├── Performance_table.xlsx
│   │   (Model | Frequency | R² | RMSE | Bias)
│   ├── Time_series_figure.png
│   └── Statistical_summary.csv
│
├── Experiment_2_Transferability/
│   ├── Spatial_transfer_results.xlsx
│   ├── Long_term_predictions.png
│   └── By_site_metrics.csv
│
└── Experiment_3_Efficiency/
    ├── Convergence_curves.png
    ├── Training_epochs.csv
    └── Computational_comparison.txt
```

**Each table should include:**
- Mean values
- Standard deviations (mean ± SD)
- All model comparisons (Physics model + LSTM + PI-LSTM)
- Multiple sites (at least 3-5)

---

### **CATEGORY 6: FIGURES (PUBLICATION-READY)**
✅ Send me:
- [ ] Figure 1: Framework diagram (Physics + DL + Observations)
- [ ] Figure 2: Study area map with site locations
- [ ] Figure 3: Time series comparison (measured vs 3 models, multiple depths)
- [ ] Figure 4: Performance by scenario (bar charts of RMSE/Bias)
- [ ] Figure 5: Transferability results (accuracy at different sites)
- [ ] Figure 6: Long-term predictions (5-10 years of data)
- [ ] Figure 7: Training efficiency (convergence comparison)

📁 Specifications:
- Resolution: 300 dpi (for print publication)
- Format: PDF or high-res PNG
- Size: Each figure ~6" wide for journal
- Colors: Professional (colorblind-friendly)
- Fonts: 10-12 pt, readable
- All axes labeled with units
- Legends present and clear
- Captions 1-3 sentences explaining key findings

🎨 Example caption:
> "Figure 3: Observed and simulated ground temperatures at Xidatan. Panels (a-c) show 0.5m depth, (d-f) show 1.4m depth, and (g-i) show 15m depth. Columns represent training datasets of 30, 90, and 365 days. Red line: measured, Blue: GIPL2, Green: LSTM, Orange: PI-LSTM. The PI-LSTM captures seasonal variations better with limited data."

---

### **CATEGORY 7: TABLES (RESULTS SUMMARY)**
✅ Send me:

**Table 1: Site Information**
| Site | Lat | Lon | Elev(m) | Period | Depths | Data Length |
|------|-----|-----|---------|--------|--------|-------------|
| XDT  |35.72|94.13|4538    |2010-14 | 0.05-30|5 years     |
| TGL  |33.07|91.94|5100    |2010-13 | 0.02-34.5|4 years  |
| ... more sites ... |

**Table 2: Experimental Summary**
| Experiment | Scenario | Pretraining | Fine-tuning | Test | Objective |
|------------|----------|------------|------------|------|-----------|
| 1 | 1 | XDT,TGL | XDT,TGL | XDT,TGL | Annual frequency |
| 1 | 2 | XDT,TGL | XDT,TGL | XDT,TGL | Seasonal length |
| ... etc ... |

**Table 3: Performance Results (MAIN TABLE)**
| Sampling Freq | Model | XDT R² | XDT RMSE | TGL R² | TGL RMSE | Bias |
|---------------|-------|--------|----------|--------|----------|------|
| 30 days | PI-LSTM| 0.94±0.00 | 0.53±0.03 | 0.96±0.00 | 0.77±0.04 | 0.16±0.07 |
| 30 days | LSTM   | 0.67±0.06 | 1.12±0.14 | 0.78±0.14 | 1.77±0.47 | 0.09±0.33 |
| 30 days | GIPL2  | 0.78 | 1.64 | 0.86 | 2.14 | -1.28 |
| ... more scenarios ... |

📄 Send as: Excel file with separate sheets for each table

---

### **CATEGORY 8: WRITTEN CONTENT**
✅ Send me:

#### a) **Methods Description** (3-4 pages)
- Physical model equations and parameters
- Deep learning architecture details
- Training strategy (two-stage approach)
- Data sources and preprocessing
- Experimental design details

#### b) **Results Interpretation** (2-3 pages)
- Findings from each experiment
- Key statistics and comparisons
- Interpretation of improvements
- Performance across different scenarios

#### c) **Discussion** (2-3 pages)
- Why physics-informed learning works
- Comparison to existing methods
- Limitations and constraints
- Future improvements needed
- Broader implications

#### d) **References** (1-2 pages)
- At least 50-70 relevant papers
- Organized by topic
- In standard citation format

📝 Format: Word document (.docx) or Markdown (.md)

---

### **CATEGORY 9: CODE & SOFTWARE**
✅ Send me:
- [ ] GitHub repository (public, well-documented)
- [ ] README.md with setup instructions
- [ ] requirements.txt or environment.yml
- [ ] Well-commented source code
- [ ] Sample data to test code
- [ ] Expected output example

📦 Folder structure:
```
physics_informed_ml_project/
├── README.md (Setup & usage instructions)
├── requirements.txt (Python dependencies)
├── environment.yml (Conda environment)
│
├── src/
│   ├── physical_model.py (GIPL2 wrapper or similar)
│   ├── deep_learning_model.py (LSTM architecture)
│   ├── data_preprocessing.py (Load & prepare data)
│   ├── train.py (Two-stage training: pretrain + fine-tune)
│   ├── evaluate.py (Calculate RMSE, Bias, R²)
│   └── visualization.py (Create publication figures)
│
├── data/
│   ├── sample_input/ (Example input data)
│   └── sample_output/ (Expected outputs)
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_model_training.ipynb
│   └── 03_results_analysis.ipynb
│
└── configs/
    ├── model_config.yaml (Architecture settings)
    └── training_config.yaml (Hyperparameters)
```

---

### **CATEGORY 10: VALIDATION & DOCUMENTATION**
✅ Send me:
- [ ] Data quality report (missing values, outliers, corrections)
- [ ] Model validation results (comparison to observations)
- [ ] Reproducibility guide (step-by-step to get results)
- [ ] Uncertainty quantification document
- [ ] Sensitivity analysis results

📋 Format: Markdown or PDF

---

## 📋 SUBMISSION CHECKLIST

Before sending materials, verify:

### Data Files
- [ ] All observation data provided (minimum 3 sites, 3+ years each)
- [ ] Data in standard format (CSV with headers)
- [ ] Units clearly specified
- [ ] Missing values documented
- [ ] Site metadata included (location, sensors, accuracy)

### Meteorological Data
- [ ] Air temperature (daily, 10+ years)
- [ ] Snow depth or precipitation (daily, 10+ years)
- [ ] Other forcing variables if used
- [ ] Data sources documented with URLs
- [ ] Validation statistics provided

### Model Code
- [ ] Physical model: Working code or documentation
- [ ] Deep learning: Complete architecture definition
- [ ] Training: Full training and fine-tuning scripts
- [ ] Evaluation: Code to calculate RMSE, Bias, R²
- [ ] All dependencies listed with versions

### Results
- [ ] Performance tables (Excel with all metrics)
- [ ] All figures (300 dpi, publication-ready)
- [ ] Raw data files (CSV of predictions vs. observations)
- [ ] Statistical analysis (significance tests, confidence intervals)
- [ ] Supplementary results for all sites

### Documentation
- [ ] Methods description (complete and clear)
- [ ] Results interpretation
- [ ] Discussion of findings
- [ ] References (50-70+ papers)
- [ ] Data availability statement (with URLs)
- [ ] Code availability statement (with GitHub link)

### Quality Checks
- [ ] All figures have captions
- [ ] All tables have titles
- [ ] Figures/tables referenced in text
- [ ] Consistent notation throughout
- [ ] Proper citations
- [ ] No grammatical errors
- [ ] Consistent formatting

---

## 🚀 RECOMMENDED DELIVERY ORDER

**Step 1:** Send research problem + literature review (Week 1)
- What you're predicting
- Why you need physics-informed approach
- Key papers in your field

**Step 2:** Send data + physical model (Week 2-3)
- All observation data files
- Meteorological forcing data
- Physical model code/documentation
- Data quality report

**Step 3:** Send deep learning model (Week 4)
- Model architecture description
- Complete training code
- Hyperparameter specifications
- Requirements file

**Step 4:** Send experimental results (Week 5-6)
- All results tables
- All figures (high-res)
- Raw prediction files
- Statistical analysis

**Step 5:** Send written content (Week 7)
- Methods section
- Results interpretation
- Discussion
- References

**Step 6:** Final manuscript (Week 8)
- Complete integrated manuscript
- All supplementary materials
- GitHub repository link
- Data availability links

---

## ✉️ HOW TO ORGANIZE & SEND

**Option 1: Cloud Storage (Recommended)**
```
Compress everything:
- Create folder: Your_Project_Name/
  - 01_Data/
  - 02_Models/
  - 03_Code/
  - 04_Results/
  - 05_Figures/
  - 06_Writing/

Upload to: Google Drive, Dropbox, or OneDrive
Share link with me
```

**Option 2: GitHub Repository**
```
Create public repository with all code
Add data files (or links to data)
Include complete README
Share GitHub link
```

**Option 3: Email**
```
For small files only (<50MB)
Organize clearly with file structure
Use descriptive file names
Include index/manifest
```

---

## 📊 EXAMPLE: WHAT GOOD DATA LOOKS LIKE

**CSV format (Observations):**
```
Date,Depth_m,Temperature_C,Measurement_Error_C
2010-01-01,0.05,-8.3,0.1
2010-01-01,0.1,-8.1,0.1
2010-01-01,0.2,-7.9,0.1
2010-01-02,0.05,-8.5,0.1
...
```

**Excel Results Table:**
```
Sampling_Frequency_days | Model | Site | R2 | RMSE_C | Bias_C | R2_StdDev | RMSE_StdDev | Bias_StdDev
30 | PI-LSTM | XDT | 0.94 | 0.53 | 0.00 | 0.00 | 0.03 | 0.03
30 | LSTM | XDT | 0.67 | 1.12 | 0.06 | 0.06 | 0.14 | 0.14
30 | GIPL2 | XDT | 0.78 | 1.64 | -1.28 | NA | NA | NA
...
```

**Metadata file (Site_1_metadata.txt):**
```
Site Name: Xidatan (XDT)
Latitude: 35.72°N
Longitude: 94.13°E
Altitude: 4538 m
Monitoring Period: 2010-2014
Data Frequency: Daily
Measurement Depths: 0.05, 0.1, 0.2, 0.4, 0.5, 0.8, 1, 1.4, 1.6, 1.8, 2, 2.4, 2.5, 3.5, 4, 4.5, 5-20 (1m intervals), 22, 24, 26, 28, 30 m
Measurement Accuracy: ±0.1°C (thermistor sensor)
Measurement Error: <0.1°C
Data Quality: 95% complete, no gaps >30 days
Sensor Type: Thermistor array (created at State Key Lab of Frozen Soil Engineering)
Ground Composition: [soil texture, organic content, moisture]
Vegetation: [type and coverage]
Data Source: National Tibetan Plateau Data Center (https://data.tpdc.ac.cn/)
```

---

## 💾 FILE NAMING CONVENTION

Use clear, consistent names:

```
✅ GOOD:
  - XDT_GroundTemperature_0.05m_Daily_2010-2014.csv
  - TGL_SiteMetadata_Coordinates_Sensor.txt
  - PI-LSTM_vs_LSTM_vs_GIPL2_RMSE_Comparison.xlsx
  - Figure_01_Framework_Diagram_v2.pdf
  - Paper_Methods_Section_Draft_v3.docx

❌ AVOID:
  - data1.csv
  - results.xlsx
  - figure.png
  - paper.doc
```

---

**Ready to send your materials? Follow the categories above and organize by phases. Let me know which phase you're in!**
