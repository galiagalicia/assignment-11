# Module 11 Assignment: Data Visualization with Matplotlib
# SunCoast Retail Visual Analysis

# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Welcome message
print("=" * 60)
print("SUNCOAST RETAIL VISUAL ANALYSIS")
print("=" * 60)

# ----- USE THE FOLLOWING CODE TO CREATE SAMPLE DATA (DO NOT MODIFY) -----
# Create a seed for reproducibility
np.random.seed(42)

# Generate dates for 8 quarters (Q1 2022 - Q4 2023)
quarters = pd.date_range(start='2022-01-01', periods=8, freq='Q')
quarter_labels = ['Q1 2022', 'Q2 2022', 'Q3 2022', 'Q4 2022', 
                 'Q1 2023', 'Q2 2023', 'Q3 2023', 'Q4 2023']

# Store locations
locations = ['Tampa', 'Miami', 'Orlando', 'Jacksonville']

# Product categories
categories = ['Electronics', 'Clothing', 'Home Goods', 'Sporting Goods', 'Beauty']

# Generate quarterly sales data for each location and category
quarterly_data = []

for quarter_idx, quarter in enumerate(quarters):
    for location in locations:
        for category in categories:
            # Base sales with seasonal pattern (Q4 higher, Q1 lower)
            base_sales = np.random.normal(loc=100000, scale=20000)
            seasonal_factor = 1.0
            if quarter.quarter == 4:  # Q4 (holiday boost)
                seasonal_factor = 1.3
            elif quarter.quarter == 1:  # Q1 (post-holiday dip)
                seasonal_factor = 0.8
            
            # Location effect
            location_factor = {
                'Tampa': 1.0,
                'Miami': 1.2,
                'Orlando': 0.9,
                'Jacksonville': 0.8
            }[location]
            
            # Category effect
            category_factor = {
                'Electronics': 1.5,
                'Clothing': 1.0,
                'Home Goods': 0.8,
                'Sporting Goods': 0.7,
                'Beauty': 0.9
            }[category]
            
            # Growth trend over time (5% per year, quarterly compounded)
            growth_factor = (1 + 0.05/4) ** quarter_idx
            
            # Calculate sales with some randomness
            sales = base_sales * seasonal_factor * location_factor * category_factor * growth_factor
            sales = sales * np.random.normal(loc=1.0, scale=0.1)  # Add noise
            
            # Advertising spend (correlated with sales but with diminishing returns)
            ad_spend = (sales ** 0.7) * 0.05 * np.random.normal(loc=1.0, scale=0.2)
            
            # Record
            quarterly_data.append({
                'Quarter': quarter,
                'QuarterLabel': quarter_labels[quarter_idx],
                'Location': location,
                'Category': category,
                'Sales': round(sales, 2),
                'AdSpend': round(ad_spend, 2),
                'Year': quarter.year
            })

# Create customer data
customer_data = []
total_customers = 2000

# Age distribution parameters for each location
age_params = {
    'Tampa': (45, 15),      # Older demographic
    'Miami': (35, 12),      # Younger demographic
    'Orlando': (38, 14),    # Mixed demographic
    'Jacksonville': (42, 13)  # Middle-aged demographic
}

for location in locations:
    # Generate ages based on location demographics
    mean_age, std_age = age_params[location]
    customer_count = int(total_customers * {
        'Tampa': 0.3,
        'Miami': 0.35,
        'Orlando': 0.2,
        'Jacksonville': 0.15
    }[location])
    
    ages = np.random.normal(loc=mean_age, scale=std_age, size=customer_count)
    ages = np.clip(ages, 18, 80).astype(int)  # Ensure ages are between 18-80
    
    # Generate purchase amounts
    for age in ages:
        # Younger and older customers spend differently across categories
        if age < 30:
            category_preference = np.random.choice(categories, p=[0.3, 0.3, 0.1, 0.2, 0.1])
        elif age < 50:
            category_preference = np.random.choice(categories, p=[0.25, 0.2, 0.25, 0.15, 0.15])
        else:
            category_preference = np.random.choice(categories, p=[0.15, 0.1, 0.35, 0.1, 0.3])
        
        # Purchase amount based on age and category
        base_amount = np.random.gamma(shape=5, scale=20)
        
        # Product tier (budget, mid-range, premium)
        price_tier = np.random.choice(['Budget', 'Mid-range', 'Premium'], 
                                     p=[0.3, 0.5, 0.2])
        
        tier_factor = {'Budget': 0.7, 'Mid-range': 1.0, 'Premium': 1.8}[price_tier]
        
        purchase_amount = base_amount * tier_factor
        
        customer_data.append({
            'Location': location,
            'Age': age,
            'Category': category_preference,
            'PurchaseAmount': round(purchase_amount, 2),
            'PriceTier': price_tier
        })

# Create DataFrames
sales_df = pd.DataFrame(quarterly_data)
customer_df = pd.DataFrame(customer_data)

# Add some calculated columns
sales_df['Quarter_Num'] = sales_df['Quarter'].dt.quarter
sales_df['SalesPerDollarSpent'] = sales_df['Sales'] / sales_df['AdSpend']

# Print data info
print("\nSales Data Sample:")
print(sales_df.head())
print("\nCustomer Data Sample:")
print(customer_df.head())
print("\nDataFrames created successfully. Ready for visualization!")
# ----- END OF DATA CREATION -----


# TODO 1: Time Series Visualization - Sales Trends
def plot_quarterly_sales_trend():
    """
    Create a line chart showing total sales for each quarter.
    REQUIRED: Return the figure object
    """
    quarterly_sales = sales_df.groupby('QuarterLabel')['Sales'].sum()
    
    fig = plt.figure(figsize=(10, 5))
    plt.plot(quarterly_sales.index, quarterly_sales.values, marker='o', label='Total Sales')
    plt.title("Overall Quarterly Sales Trend")
    plt.xlabel("Quarter")
    plt.ylabel("Total Sales ($)")
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()
    plt.tight_layout()
    return fig 


# 1.2 Create a multi-line chart comparing sales trends across locations
def plot_location_sales_comparison():
    
    location_sales= sales_df.groupby(['QuarterLabel', 'Location'])['Sales'].sum().unstack()
    
    fig = plt.figure(figsize=(10, 5))
    
    for location in location_sales.columns:
        plt.plot(location_sales.index, location_sales[location], marker='o', label=location) 
        
    plt.title("Quarterly Sales Trends by Location")
    plt.xlabel("Quarter")
    plt.ylabel("Sales ($)")
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()
    plt.tight_layout()
    return fig


# TODO 2: Categorical Comparison - Product Performance by Location
def plot_category_performance_by_location():
    
    most_recent_quarter = sales_df['Quarter'].max()
    recent_data = sales_df[sales_df['Quarter'] == most_recent_quarter]
    
    category_location_sales = recent_data.groupby(['Category', 'Location'])['Sales'].sum().unstack()
    
    fig = plt.figure(figsize=(10, 5))
    
    x = [0, 1, 2, 3, 4]
    width = 0.2
    
    plt.bar(x, category_location_sales['Tampa'], width=width, label='Tampa')
    plt.bar([i + width for i in x], category_location_sales['Miami'], width=width, label='Miami')
    plt.bar([i + 2 * width for i in x], category_location_sales['Orlando'], width=width, label='Orlando')
    plt.bar([i + 3 * width for i in x], category_location_sales['Jacksonville'], width=width, label='Jacksonville')
    
    plt.title("Category Performance by Location")
    plt.xlabel("Category")
    plt.ylabel("Sales ($)")
    plt.xticks(rotation=45)
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()
    return fig

# 2.2 Create a stacked bar chart showing the composition of sales in each location
def plot_sales_composition_by_location():
    """
    Create a stacked bar chart showing the composition of sales across categories for each location.
    REQUIRED: Return the figure object
    """
    location_category_sales = sales_df.groupby(['Location', 'Category'])['Sales'].sum().unstack()
    
    fig = plt.figure(figsize=(10, 5))
    location_category_sales.plot(kind='bar', stacked=True, ax=plt.gca())
    
    plt.title("Sales Composition by Location")
    plt.xlabel("Location")
    plt.ylabel("Sales ($)")
    plt.legend(title="Category")
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()
    return fig

# TODO 3: Relationship Analysis - Advertising and Sales
def plot_ad_spend_vs_sales():
    """
    Create a scatter plot to visualize the relationship between advertising spend and sales.
    REQUIRED: Return the figure object
    """
    fig = plt.figure(figsize=(10, 5))
        
    plt.scatter(sales_df['AdSpend'], sales_df['Sales'], alpha=0.5)
     
    # Optional trend line using NumPy
    x=sales_df['AdSpend']
    y=sales_df['Sales']
    m, b = np.polyfit(x, y, 1)
    plt.plot(x, m * x + b, linestyle='--', label='Trend Line')
    
    # Annotate outliers (highest sales)
    highest_sales_index = sales_df['Sales'].idxmax()
    highest_ad = sales_df.loc[highest_sales_index, 'AdSpend']
    highest_sales = sales_df.loc[highest_sales_index, 'Sales']
    
    plt.annotate("Highest Sales",
                 xy=(highest_ad, highest_sales),
                 xytext=(highest_ad + 20, highest_sales +20000),
                 arrowprops=dict(facecolor='black', shrink=0.05))
    
    plt.title("Advertising Spend vs. Sales")
    plt.xlabel("Advertising Spend ($)")
    plt.ylabel("Sales ($)")
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()
    plt.tight_layout()
    return fig 
                 
# 3.2 Create a line chart showing sales per dollar spent on advertising over time
def plot_ad_efficiency_over_time():
    """
    Create a line chart showing how efficient advertising spend has been over time.
    REQUIRED: Return the figure object
    """
    efficiency_data = sales_df.groupby('QuarterLabel')['SalesPerDollarSpent'].mean()
    
    fig = plt.figure(figsize=(10, 5))
    plt.plot(efficiency_data.index, efficiency_data.values, marker='o', label='Ad Efficiency')
    plt.title("Sales Per Dollar Spend on Advertising Over Time")
    plt.xlabel("Quarter")
    plt.ylabel("Average Sales Per Dollar on Ad")
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()
    plt.tight_layout()
    return fig

# TODO 4: Distribution Analysis - Customer Demographics
def plot_customer_age_distribution():
    fig = plt.figure(figsize=(12, 10))
    """
    Create histograms showing the age distribution of customers, both overall and by location.
    REQUIRED: Return the figure object
    """
    # Overall Customer Age Distribution
    plt.subplot(3, 2, 1)
    plt.hist(customer_df['Age'], bins=15, edgecolor='black')
    plt.title("Overall Customer Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Frequency")
    
    # Tampa location
    plt.subplot(3, 2, 2)
    tampa_data = customer_df[customer_df['Location'] == 'Tampa']
    plt.hist(tampa_data['Age'], bins=15, edgecolor='black')
    plt.title("Tampa")
    
    # Miami location
    plt.subplot(3, 2 ,3)
    miami_data = customer_df[customer_df['Location'] == 'Miami']
    plt.hist(miami_data['Age'], bins=15, edgecolor='black')
    plt.title("Miami")
    
    # Orlando location
    plt.subplot(3, 2, 4)
    orlando_data = customer_df[customer_df['Location'] == 'Orlando']
    plt.hist(orlando_data['Age'], bins=15, edgecolor='black')
    plt.title("Orlando")
    
    # Jacksonville location
    plt.subplot(3, 2, 5)
    jacksonville_data = customer_df[customer_df['Location'] == 'Jacksonville']
    plt.hist(jacksonville_data['Age'], bins=15, edgecolor='black')
    plt.title("Jacksonville")
    
    plt.tight_layout()
    return fig

# 4.2 Create box plots comparing purchase amounts by age groups
def plot_purchase_by_age_group():
    """
    Create box plots showing purchase amounts across different age groups.
    REQUIRED: Return the figure object
    """
    customer_df['AgeGroup'] = pd.cut(
        customer_df['Age'],
        bins=[17, 30, 45, 60, 100],
        labels= ['18-30', '31-45', '46-60', '61+']
    )
    
    age_group_data = []
    age_labels = ['18-30', '31-45', '46-60', '61+']
    
    for label in age_labels:
        group_data = customer_df[customer_df['AgeGroup'] == label]['PurchaseAmount']
        age_group_data.append(group_data)
        
    fig = plt.figure(figsize=(8, 5))
    plt.boxplot(age_group_data, labels=age_labels)
    
    plt.title("Purchase Amounts by Age Group")
    plt.xlabel("Age Group")
    plt.ylabel("Purchase Amount ($)")
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()
    return fig



# TODO 5: Sales Distribution - Pricing Tiers
def plot_purchase_amount_distribution():
    """
    Create a histogram showing the distribution of purchase amounts.
    REQUIRED: Return the figure object
    """
    fig = plt.figure(figsize=(8, 5))
    plt.hist(customer_df['PurchaseAmount'], bins=20, edgecolor='black')
    
    plt. title("Distribution of Purchase Amounts")
    plt.xlabel("Purchase Amount ($)")
    plt.ylabel("Frequency")
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()
    return fig 
    
# 5.2 Create a pie chart showing sales breakdown by price tier
def plot_sales_by_price_tier():
    """
    Create a pie chart showing the breakdown of sales by price tier.
    REQUIRED: Return the figure object
    """
    price_tier_sales = customer_df.groupby('PriceTier')['PurchaseAmount'].sum()
    
    largest_tier = price_tier_sales.idxmax()
    explode_values = []
    
    for tier in price_tier_sales.index:
        if tier == largest_tier:
            explode_values.append(0.08)
        else:
            explode_values.append(0)
            
    fig = plt.figure(figsize=(8, 8))
    plt.pie(price_tier_sales.values,
            labels=price_tier_sales.index,
            autopct='%1.1f%%',
            startangle=90,
            explode=explode_values)
    
    plt.title("Sales Breakdown by Price Tier")
    plt.tight_layout()
    return fig
    
# TODO 6: Market Share Analysis
def plot_category_market_share():
    """
    Create a pie chart showing the market share of each product category.
    REQUIRED: Return the figure object
    """
    category_sales = sales_df.groupby('Category')['Sales'].sum()
    
    largest_category = category_sales.idxmax()
    explode_values = []
    
    for category in category_sales.index:
        if category == largest_category:
            explode_values.append(0.08)
        else:
            explode_values.append(0)
            
    fig = plt.figure(figsize=(8, 8))
    plt.pie(category_sales.values,
            labels=category_sales.index,
            autopct='%1.1f%%',
            startangle=90,
            explode=explode_values)
    
    plt.title("Category Market Share")
    plt.tight_layout()
    return fig 

# 6.2 Create a pie chart showing sales breakdown by location
def plot_location_sales_distribution():
    """
    Create a pie chart showing the distribution of sales across different store locations.
    REQUIRED: Return the figure object
    """
    location_sales = sales_df.groupby('Location')['Sales'].sum()
    
    fig = plt.figure(figsize=(7, 7))
    plt.pie(location_sales.values,
            labels=location_sales.index,
            autopct='%1.1f%%',
            startangle=90)
    
    plt.title("Sales Distribution by Location")
    plt.tight_layout()
    return fig 


# TODO 7: Comprehensive Dashboard
def create_business_dashboard():
    """
    Create a comprehensive dashboard with multiple subplots highlighting key business insights.
    REQUIRED: Return the figure object with at least 4 subplots
    """
    fig = plt.figure(figsize=(14, 10))
    
    # Quarterly sales trend
    plt.subplot(2, 2, 1)
    quarterly_sales = sales_df.groupby('QuarterLabel')['Sales'].sum()
    plt.plot(quarterly_sales.index, quarterly_sales.values, marker='o')
    plt.title("Quarter Sales Trend")
    plt.xlabel("Quarter")
    plt.ylabel("Sales ($)")
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.5)
    
    # Sales by location
    plt.subplot(2, 2, 2)
    location_sales = sales_df.groupby('Location')['Sales'].sum()
    plt.bar(location_sales.index, location_sales.values)
    plt.title("Sales by Location")
    plt.xlabel("Location")
    plt.ylabel("Sales ($)")
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    
    # Ad spend vs sales
    plt.subplot(2, 2, 3)
    plt.scatter(sales_df['AdSpend'], sales_df['Sales'], alpha=0.5)
    plt.title("Ad Spend vs Sales")
    plt.xlabel("Ad Spend ($)")
    plt.ylabel("Sales ($)")
    plt.grid(True, linestyle='--', alpha=0.5)
    
    # Sales by price tier
    plt.subplot(2, 2, 4)
    price_tier_sales = customer_df.groupby('PriceTier')['PurchaseAmount'].sum()
    plt.pie(price_tier_sales.values,
            labels=price_tier_sales.index,
            autopct='%1.1f%%',
            startangle=90)
    plt.title("Sales by Price Tier")
    
    plt.tight_layout()
    return fig
    


# Main function to execute all visualizations
# REQUIRED: Do not modify this function name
def main():
    print("\n" + "=" * 60)
    print("SUNCOAST RETAIL VISUAL ANALYSIS RESULTS")
    print("=" * 60)
    
    # REQUIRED: Call all visualization functions and store figures
    # Store each figure in a variable for potential saving/display
    
    # Time Series Analysis
    fig1 = plot_quarterly_sales_trend()
    fig2 = plot_location_sales_comparison()
    
    # Categorical Comparison
    fig3 = plot_category_performance_by_location()
    fig4 = plot_sales_composition_by_location()
    
    # Relationship Analysis
    fig5 = plot_ad_spend_vs_sales()
    fig6 = plot_ad_efficiency_over_time()
    
    # Distribution Analysis
    fig7 = plot_customer_age_distribution()
    fig8 = plot_purchase_by_age_group()
    
    # Sales Distribution
    fig9 = plot_purchase_amount_distribution()
    fig10 = plot_sales_by_price_tier()
    
    # Market Share Analysis
    fig11 = plot_category_market_share()
    fig12 = plot_location_sales_distribution()
    
    # Comprehensive Dashboard
    fig13 = create_business_dashboard()
    
    # REQUIRED: Add business insights summary
    print("\nKEY BUSINESS INSIGHTS:")
    print("- Sales trend upward over time, with stronger performance in Q4.")
    print("- Miami has higher sales compared to the other locations.")
    print("- Electronics is one of the leading product categories.")
    print("- Higher advertising spend has a positive relationship with sales.")
    print("- Mid-range and premium tiers make up a large potion of purchase value.")
    print("- Customer age distributions are different across store locations.")
    
    # Your insights here based on the visualizations
    
    # Display all figures
    plt.show()

# Run the main function
if __name__ == "__main__":
    main()