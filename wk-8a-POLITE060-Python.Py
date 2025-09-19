

# Preview the data
print(df.head())
print(df.info())

import pandas as pd

# Load metadata
df = pd.read_csv('metadata.csv', low_memory=False)

# Preview
df.head()
🔍 Step 2: Basic Data Cleaning
python
# Keep only relevant columns
df = df[['title', 'abstract', 'authors', 'publish_time', 'journal']]

# Drop rows with missing abstracts
df = df.dropna(subset=['abstract'])

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
📊 Step 3: Create the Streamlit App
python
import streamlit as st

st.title("CORD-19 Research Explorer")

# Sidebar search
keyword = st.sidebar.text_input("Search keyword in abstracts")

# Filter by keyword
if keyword:
    results = df[df['abstract'].str.contains(keyword, case=False, na=False)]
else:
    results = df

st.write(f"Showing {len(results)} articles")

# Show results
st.dataframe(results[['title', 'authors', 'publish_time', 'journal']].head(20))
📈 Step 4: Add a Publication Trend Chart
python
import matplotlib.pyplot as plt

# Group by month
pub_trend = results['publish_time'].dt.to_period('M').value_counts().sort_index()

# Plot
fig, ax = plt.subplots()
pub_trend.plot(kind='bar', ax=ax)
st.pyplot(fig)
🚀 Run the App
Save your script as app.py and run:

bash
streamlit run app.py