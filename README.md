# Healthcare Dashboard – Patient Data Analysis and Visualization

## 1. Project Overview

The Healthcare Dashboard is a Python-based data analysis and visualization project designed to analyze patient information. It uses patient records stored in a CSV file to perform data cleaning, statistical analysis, and graphical visualization.

The project helps understand patient demographics, disease distribution, gender ratios, and age distribution through charts and graphs.

## 2. Technologies Used

- **Python** – Main programming language.
- **Pandas** – Data loading, cleaning, and manipulation.
- **NumPy** – Numerical operations and data analysis.
- **Matplotlib** – Graphical data visualization.
- **Seaborn** – Statistical data visualization.
- **Flask** – Web application framework.
- **HTML** – Dashboard and file upload interface.
- **CSV** – Stores patient records.

## 3. Project Structure

```text
Healthcare Dashbord/
│
├── index.html
├── dashbord.html
├── patient_data.csv
│
├── Data_Cleaning.py
├── Data_Analysis.py
├── DataVisualize.py
├── datav sea.py
├── datavisu histo.py
├── optimal enhacement.py
│
├── data visualization chart.png
├── histogram.png
└── part2.png
```

## 4. Project Features

1. Patient data management using CSV files.
2. Data cleaning and preprocessing.
3. Handling missing patient information.
4. Calculating patient stay duration.
5. Disease-wise patient count analysis.
6. Gender distribution visualization.
7. Age distribution using histograms.
8. Graphical representation of healthcare data.
9. HTML-based patient data upload interface.
10. Flask-based dashboard implementation.

## 5. Modules Description

### A. Data Cleaning
File: `Data_Cleaning.py`

- Reads patient information from CSV.
- Converts admission and discharge dates.
- Calculates patient stay duration.
- Handles missing names, ages, and gender values.
- Removes records with missing disease information.

### B. Data Analysis
File: `Data_Analysis.py`

- Groups patients according to diseases.
- Calculates average hospital stay duration.
- Analyzes gender distribution.
- Divides patients into age groups.
- Generates charts for analysis.

### C. Data Visualization
File: `DataVisualize.py`

- Creates a pie chart for gender distribution.
- Uses Matplotlib and Seaborn.
- Provides graphical representation of patient information.

### D. Disease-wise Visualization
File: `datav sea.py`

- Reads patient data.
- Counts patients according to disease.
- Generates a bar chart.

### E. Age Distribution
File: `datavisu histo.py`

- Analyzes patient ages.
- Creates a histogram.
- Displays the distribution of patient ages.

### F. Web Dashboard
Files: `index.html`, `dashbord.html`, `optimal enhacement.py`

- Provides a patient data upload interface.
- Uses Flask for backend processing.
- Reads uploaded CSV files.
- Generates a disease-wise patient chart for the dashboard.

## 6. Installation Requirements

Install Python and the required libraries.

Open the terminal and execute:

```bash
pip install pandas numpy matplotlib seaborn flask
```

## 7. How to Run the Project

### Step 1: Extract the Project
Extract the Healthcare Dashbord ZIP file.

### Step 2: Open in VS Code
Open the extracted folder in Visual Studio Code.

### Step 3: Install Dependencies

```bash
pip install pandas numpy matplotlib seaborn flask
```

### Step 4: Run Data Cleaning

```bash
python Data_Cleaning.py
```

### Step 5: Run Data Analysis

```bash
python Data_Analysis.py
```

### Step 6: Run Data Visualization

```bash
python DataVisualize.py
```

### Step 7: Run Disease-wise Chart

```bash
python "datav sea.py"
```

### Step 8: Run Age Distribution Chart

```bash
python "datavisu histo.py"
```

### Step 9: Start the Web Dashboard

The Flask application is intended to run using:

```bash
python "optimal enhacement.py"
```

After correcting the Flask route decorators and template folder structure, open:

```text
http://127.0.0.1:5000/
```

**Note:** The supplied Flask script needs corrections before the web dashboard can run successfully. The HTML templates should also be placed inside a `templates` folder.

## 8. Dataset Description

The project uses `patient_data.csv`.

The dataset contains the following columns:

- Name
- Age
- Gender
- Disease
- Admission Date
- Discharge Date

## 9. Expected Output

The project generates visualizations such as:

- Disease-wise Patient Count (Bar Chart)
- Gender Ratio (Pie Chart)
- Age Distribution (Histogram)

## 10. Future Enhancements

- Add secure login and registration.
- Connect the dashboard to a database.
- Add advanced patient record management.
- Generate automated healthcare reports.
- Add interactive charts and graphs.
- Improve dashboard design and responsiveness.
- Implement patient search and filtering.

## 11. Conclusion

The Healthcare Dashboard project demonstrates how Python can be used for healthcare data cleaning, analysis, and visualization. It converts raw patient information into meaningful charts and statistical insights.

This project provides a foundation for developing a more advanced healthcare data management and analytics system.