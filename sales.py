import pandas as pd
df = pd.read_csv("Amazon Sale Report.csv", encoding="latin1")  
print(df.head())
print(df.columns)
print(df.isnull().sum()) # Check missing values
df = df.drop_duplicates() # Remove duplicates
df['Date'] = pd.to_datetime(df['Date'], errors='coerce') # Convert date column
print(df.info())
print(df.describe())
print(df.nunique())
print(df['Category'].value_counts())
print(df['Fulfilment'].value_counts())
print(df['ship-state'].value_counts().head(10))
import pandas as pd
import matplotlib.pyplot as plt
df_daily = df.groupby('Date')['Amount'].sum() #sales trend
plt.figure(figsize=(10,5))
plt.plot(df_daily)
plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.show()
df_category = df.groupby('Category')['Amount'].sum().sort_values(ascending=False) #category analysis
plt.figure(figsize=(10,5))
df_category.plot(kind='bar')
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.show()
df_fulfil = df.groupby('Fulfilment')['Amount'].sum() #fulfilment analysis
plt.figure(figsize=(7,4))
df_fulfil.plot(kind='bar')
plt.title("Sales by Fulfilment Method")
plt.xlabel("Fulfilment")
plt.ylabel("Total Sales")
plt.show()
df_state = df.groupby('ship-state')['Amount'].sum().sort_values(ascending=False).head(10) #GEOGRAPHICAL ANALYSIS (TOP 10 STATES)
plt.figure(figsize=(10,5))
df_state.plot(kind='bar')
plt.title("Top 10 States by Sales")
plt.xlabel("State")
plt.ylabel("Sales")
plt.show()




