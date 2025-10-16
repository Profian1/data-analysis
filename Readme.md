## 🧠 Analyzing Data with Pandas and Visualizing Results with Matplotlib

### 📋 **Objective**

This project demonstrates how to:

- Load and explore a dataset using **Pandas**
- Perform **basic data analysis** and summarize statistics
- Create **visualizations** using **Matplotlib** and **Seaborn**
- Draw insights and communicate findings clearly

It follows the Ubuntu-inspired principles of **community**, **respect**, and **sharing knowledge** through open data and clear visualization.

---

### 🧩 **Tasks Overview**

#### **Task 1: Load and Explore the Dataset**

- Used the **Iris dataset** from `sklearn.datasets`
- Created a DataFrame and displayed the first few rows
- Checked data types and verified that there were no missing values
- Cleaned the dataset (if necessary)

#### **Task 2: Basic Data Analysis**

- Generated a statistical summary using `.describe()`
- Grouped data by species and computed mean values for each feature
- Identified interesting patterns:

  - _Setosa_ has the smallest petal and sepal sizes
  - _Virginica_ generally has the largest measurements
  - Distinct numerical patterns make species classification possible

#### **Task 3: Data Visualization**

Four types of visualizations were created:

1. 📈 **Line Chart** – Average petal length per species
2. 📊 **Bar Chart** – Comparison of average sepal width per species
3. 📉 **Histogram** – Distribution of petal lengths
4. ⚪ **Scatter Plot** – Relationship between sepal length and petal length

Each chart was labeled with titles, axis names, and legends for clarity.

---

### 🧰 **Technologies Used**

- **Python 3**
- **Pandas** – for data manipulation
- **Matplotlib** – for plotting
- **Seaborn** – for enhanced chart styling
- **scikit-learn** – to load the Iris dataset

---

### ⚙️ **How to Run the Project**

#### **Option 1: Using VS Code**

1. Clone or download this repository
2. Install required libraries:

   ```bash
   pip install pandas matplotlib seaborn scikit-learn
   ```

3. Run the Python file:

   ```bash
   python data_analysis.py
   ```

4. Charts will open in separate windows

#### **Option 2: Using Jupyter Notebook**

1. Install Jupyter:

   ```bash
   pip install notebook
   ```

2. Open the notebook:

   ```bash
   jupyter notebook
   ```

3. Run each cell to see the outputs and visualizations inline.

---

### 🔍 **Error Handling**

The program includes error handling for:

- File reading issues (e.g., missing or empty CSV files)
- Invalid URLs or incorrect file formats
- Missing values handled via `dropna()` or `fillna()`
