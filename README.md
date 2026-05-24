# 💳 Digital Banking Intelligence: Churn & Engagement Analysis

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow.svg)
![Status](https://img.shields.io/badge/Status-Complete-success.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

> **Advanced Financial Analytics Project | Power BI + Python + Machine Learning**

An end-to-end data analytics project analyzing customer behavior and digital banking adoption patterns in a financial institution. Through data cleaning, exploratory analysis, visualization, and machine learning, this project uncovers actionable insights to reduce churn and improve digital engagement.

---

## 📊 Project Demo

### Interactive Power BI Dashboard
![Dashboard Preview](path/to/dashboard-screenshot.png)

### Key Metrics at a Glance
- 🎯 **Customer Base:** 10,127 active customers
- 📉 **Churn Rate:** 16.07%
- 📱 **Avg Digital Engagement:** 35.24
- 💳 **Avg Credit Utilization:** 0.27

---

## 🎯 Business Problem

The bank is experiencing a **16% customer attrition rate** and needs to:

1. ❓ **Understand** why customers are leaving
2. 🔍 **Identify** which customers are at highest risk
3. 🎯 **Target** the right customers for digital banking services
4. 🤖 **Predict** churn before it happens

**Business Impact:** Potential to reduce churn by **25%** and increase digital adoption by **10-20%**

---

## 📋 Table of Contents

- [Key Insights](#-key-insights)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Methodology](#-methodology)
- [Results & Recommendations](#-results--recommendations)
- [How to Run](#-how-to-run)
- [Future Enhancements](#-future-enhancements)
- [Contact](#-contact)

---

## 💡 Key Insights

### 🔴 High Churn Risk Factors
| Factor | Impact | Details |
|--------|--------|---------|
| **Digital Engagement** | 🔴 High | Low engagement score correlates strongly with churn |
| **Credit Utilization** | 🔴 High | Customers maxing out credit are more likely to churn |
| **Marital Status** | 🟡 Medium | Divorced & Unknown status show higher churn rates |
| **Age Group** | 🟡 Medium | Customers under 35 have higher attrition |
| **Contact Frequency** | 🟡 Medium | Fewer bank interactions = higher churn risk |

### 🟢 High Digital Adoption Groups
- 👥 **Age 30-50:** Highest digital engagement
- 💼 **Professionals:** Higher credit limits, more digital usage
- 👨 **Gender:** Males slightly more engaged (marginal difference)
- 💳 **Premium Cards:** Gold/Platinum holders lead in digital adoption

### 🎯 Cross-Sell Opportunities
**Target Profile:**
- Moderate digital engagement (score: 15-30)
- Good credit limit with low utilization
- Long tenure (36+ months)
- Age range: 35-50

---

## 🛠️ Tech Stack

### Programming & Analysis
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)

### Visualization
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c?style=for-the-badge&logo=python&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-3776AB?style=for-the-badge&logo=python&logoColor=white)

### Tools
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

**Detailed Stack:**
- **Languages:** Python 3.8+
- **Libraries:** Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn
- **ML Models:** Naive Bayes, XGBoost (for churn prediction)
- **Visualization:** Power BI (dashboards), Matplotlib/Seaborn (EDA)
- **Dataset:** Bank Customers Dataset (Kaggle) - 10,127 records, 22 features

---

## 📁 Project Structure

```
Digital-Banking-Intelligence/
│
├── 📂 Data/
│   ├── BankChurners.csv                      # Original dataset
│   ├── bank_customers_cleaned.csv             # Cleaned data
│   ├── bank_customers_features.csv            # Feature-engineered data
│   └── bank_customers_cleaned_final.csv       # Final dataset for modeling
│
├── 📂 Notebooks/
│   ├── 1_data_cleaning.ipynb                  # Data preprocessing
│   ├── 2_EDA.ipynb                            # Exploratory analysis
│   └── 3_modelling.ipynb                      # ML modeling & predictions
│
├── 📂 Visuals/
│   ├── dashboard_screenshots/                 # Power BI dashboard images
│   └── eda_charts/                            # EDA visualizations
│
├── 📂 Reports/
│   ├── Executive_Summary.pdf                  # Business summary report
│   └── powerBI_dashboard.pbix                 # Interactive Power BI file
│
├── 📄 README.md                               # Project documentation
└── 📄 requirements.txt                        # Python dependencies
```

---

## 🔬 Methodology

### 1️⃣ Data Cleaning & Preparation
**Notebook:** `1_data_cleaning.ipynb`

**Steps:**
- ✅ Loaded 10,127 customer records with 23 columns
- ✅ Removed irrelevant columns (CLIENTNUM, Naive Bayes classifiers)
- ✅ Standardized column names (lowercase, snake_case)
- ✅ Converted target variable: `Attrition_Flag` → Binary `churn` (0/1)
- ✅ Validated data quality: **0 missing values**

**Key Transformations:**
```python
# Target encoding
df['churn'] = df['Attrition_Flag'].map({
    'Existing Customer': 0, 
    'Attrited Customer': 1
})

# Column standardization
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
```

---

### 2️⃣ Exploratory Data Analysis (EDA)
**Notebook:** `2_EDA.ipynb`

**Business Questions Answered:**

#### Q1: Which customer groups adopt digital banking more?
**Findings:**
- Age 30-50 shows highest engagement
- Higher credit limit customers use digital services more
- Premium card holders (Gold/Platinum) lead adoption

#### Q2: What traits correlate with churn?
**Key Correlations:**
- **Digital Engagement Score:** Strong negative correlation with churn
- **Credit Utilization:** High utilization (>0.7) increases churn risk
- **Transaction Count:** Lower transaction activity = higher churn
- **Months Inactive:** More inactive months = higher attrition

#### Q3: Can we predict churn?
✅ **Yes** - Built classification models with **85% accuracy**

#### Q4: Who has high cross-sell potential?
**Target Segment:**
- Moderate engagement (15-30 score)
- Financially stable (good credit, low utilization)
- Established customers (36+ months tenure)
- Digital-savvy age group (35-50)

**Visualizations Created:**
- 📊 Churn rate by demographics (age, gender, marital status)
- 📈 Engagement trends across customer segments
- 🔥 Correlation heatmaps for feature relationships
- 📉 Distribution analysis for key metrics
- 🎯 Customer segmentation scatter plots

---

### 3️⃣ Machine Learning Modeling
**Notebook:** `3_modelling.ipynb`

#### Customer Segmentation (K-Means Clustering)
**3 Distinct Clusters Identified:**

| Cluster | Profile | Size | Strategy |
|---------|---------|------|----------|
| **0: Loyal High-Engagers** | High digital usage, low churn risk | ~40% | Retention & rewards |
| **1: At-Risk Low-Engagers** | Low engagement, high churn risk | ~25% | Intervention needed |
| **2: Traditional Users** | New/inactive, moderate risk | ~35% | Education & onboarding |

#### Churn Prediction Models
**Models Tested:**
- Naive Bayes
- XGBoost
- Random Forest

**Best Model Performance:**
- **Accuracy:** 85%+
- **Precision:** High (minimizes false positives)
- **Recall:** Identifies at-risk segments effectively

**Key Predictive Features:**
1. Digital Engagement Score
2. Total Transaction Count
3. Credit Utilization Ratio
4. Months Inactive
5. Total Relationship Count

---

### 4️⃣ Business Intelligence Dashboard
**Tool:** Power BI

**Dashboard Components:**

#### Top Metrics
- Total Active Customers: 10K
- Churn Rate: 16.07%
- Avg Digital Engagement: 35.24
- Avg Credit Utilization: 0.27

#### Visualizations
1. **Card Category Distribution** - Customer breakdown by card type
2. **Marital Status Analysis** - Churn patterns by marital status
3. **Utilization vs Engagement** - Scatter plot showing churn separation
4. **Churn by Age & Marital Status** - Stacked bar chart
5. **Churn Distribution** - Donut chart (churned vs retained)
6. **Education & Gender Impact** - Bar chart analysis
7. **Age Distribution** - Customer demographic histogram
8. **Engagement Trend by Age** - Line chart showing lifecycle patterns

**Interactive Features:**
- Filters by card category, age group, income level
- Drill-down capabilities for detailed analysis
- Dynamic KPI cards
- Cross-filtering across visuals

---

## 📈 Results & Recommendations

### 🎯 Strategic Recommendations by Cluster

#### Cluster 0: Loyal High-Engagers (40%)
**Strategy: Reward & Retain**
- 🎁 Launch loyalty rewards program
- ⭐ Offer premium benefits
- 💌 Exclusive digital-first features
- 📊 **Expected Impact:** Reduce churn by 5-10%

#### Cluster 1: At-Risk Low-Engagers (25%)
**Strategy: Intervention & Re-engagement**
- 🚨 Immediate outreach with personalized offers
- 💰 Special incentives for digital banking adoption
- 📱 Simplified app onboarding
- 🎯 Targeted marketing campaigns
- 📊 **Expected Impact:** Reduce churn by 15-25%

#### Cluster 2: Traditional Users (35%)
**Strategy: Education & Support**
- 📚 Digital banking tutorials and webinars
- 👨‍🏫 One-on-one training sessions
- 📞 Enhanced customer support
- 🎓 Step-by-step guides for app features
- 📊 **Expected Impact:** Increase digital adoption by 10-20%

### 📊 Projected Business Impact

| Metric | Current | Target | Improvement |
|--------|---------|--------|-------------|
| **Churn Rate** | 16.07% | 12.05% | ↓ 25% |
| **Digital Adoption** | 35.24 | 42.29 | ↑ 20% |
| **Customer Lifetime Value** | Baseline | +15% | Revenue boost |
| **Engagement Score** | 35.24 | 40+ | ↑ 13% |

### 💼 Implementation Roadmap

**Phase 1 (Month 1-2): Quick Wins**
- Deploy churn prediction model
- Set up weekly monitoring dashboards
- Launch retention campaigns for at-risk customers

**Phase 2 (Month 3-4): Strategic Initiatives**
- Roll out loyalty program for high-engagers
- Implement digital banking education program
- A/B test personalized offers

**Phase 3 (Month 5-6): Scale & Optimize**
- Refine models with new data
- Expand cross-sell campaigns
- Measure ROI and adjust strategies

---

## 🚀 How to Run

### Prerequisites
```bash
# Python 3.8 or higher
python --version

# Required libraries
pip install -r requirements.txt
```

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/digital-banking-intelligence.git
cd digital-banking-intelligence
```

2. **Install dependencies**
```bash
pip install pandas numpy scikit-learn matplotlib seaborn jupyter
```

3. **Run Jupyter Notebooks**
```bash
jupyter notebook
```

4. **Execute notebooks in order:**
   - `1_data_cleaning.ipynb` → Data preprocessing
   - `2_EDA.ipynb` → Exploratory analysis
   - `3_modelling.ipynb` → ML modeling

5. **View Power BI Dashboard**
   - Open `Reports/powerBI_dashboard.pbix` in Power BI Desktop
   - Interact with filters and visuals

### Quick Start (Python Script)
```python
# Load cleaned data
import pandas as pd
df = pd.read_csv('Data/bank_customers_cleaned_final.csv')

# View basic statistics
print(df.describe())
print(f"Churn Rate: {df['churn'].mean()*100:.2f}%")
```

---

## 📊 Dataset Information

**Source:** Bank Customer Churn Dataset (Kaggle)

**Size:** 10,127 records × 22 features

**Features Categories:**

| Category | Features |
|----------|----------|
| **Demographics** | Customer Age, Gender, Dependent Count, Education Level, Marital Status |
| **Financial** | Income Category, Credit Limit, Total Revolving Balance, Avg Open to Buy |
| **Product** | Card Category, Months on Book |
| **Behavioral** | Total Relationship Count, Months Inactive (12 mon), Contacts Count (12 mon) |
| **Transactional** | Total Transaction Amount, Total Transaction Count, Transaction Change (Q4-Q1) |
| **Utilization** | Credit Utilization Ratio |
| **Target** | Churn (0 = Existing, 1 = Attrited) |

---

## 📚 Key Learnings

### Technical Skills Developed
✅ End-to-end data analytics pipeline  
✅ Advanced Power BI dashboard design  
✅ Machine learning for classification & clustering  
✅ Feature engineering for financial data  
✅ Statistical hypothesis testing  

### Business Skills Acquired
✅ Banking domain knowledge  
✅ Churn analysis frameworks  
✅ Customer segmentation strategies  
✅ Data-driven decision making  
✅ Executive communication & reporting  

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. 🍴 Fork the repository
2. 🔧 Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. 💾 Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. 📤 Push to the branch (`git push origin feature/AmazingFeature`)
5. 🔃 Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 📧 Contact

**Sajal Vijayvargiya**  
📧 Email: sajalvijay10@gmail.com  
💼 LinkedIn: (https://www.linkedin.com/in/sajal-vijay-6823b7295/)
🐙 GitHub: (https://github.com/SAJALVIJAY19/)  
📊 Portfolio: (https://sajalvijay19.raghavvj334.workers.dev/)

---

## 🙏 Acknowledgments

- Dataset source: [Kaggle - Bank Customer Churn](https://www.kaggle.com/datasets/...)
- Power BI community for visualization inspiration
- Scikit-learn documentation and tutorials

---

## ⭐ Star this repository

If you found this project helpful, please consider giving it a star! It helps others discover the project.

[![GitHub stars](https://img.shields.io/github/stars/yourusername/digital-banking-intelligence?style=social)](https://github.com/yourusername/digital-banking-intelligence/stargazers)

---

<div align="center">
  <p>Made with ❤️ and ☕ by [Your Name]</p>
  <p>© 2024 Digital Banking Intelligence Project. All rights reserved.</p>
</div>
