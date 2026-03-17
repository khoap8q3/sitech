# SiTech Engineering Exit Data Analysis and Reporting

# Running the analysis using Miniforge
## Outputs for current attrition data survey
```
python Sitech.py 
```
## Outputs for LDA modeling for attrition analysis 
```
python AI_column_import_xsl_windows.py
```

### Note: 
Script shall be run in any conda env with python=3.14.3

Pre-installed lib in the conda env prior to running running AI_column_import_xsl_windows.py
- pandas
- matplotlib
- nltk
- textblob
- genism

Add the following to download stopwords for the first time running AI_column_import_xsl_windows.py
```
nltk.download('stopwords')
```
