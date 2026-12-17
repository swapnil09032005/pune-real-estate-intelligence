import streamlit as st
import pandas as pd
import plotly.express as px
import pickle
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import seaborn as sns




st.set_page_config(page_title="Analytics", page_icon="📄")

st.title('Analytics')


new_df = pd.read_csv('datasets/data_viz1.csv')
feature_text = pickle.load(open('datasets/feature_text.pkl', 'rb'))

group_df = new_df.groupby('locality')[['price', 'price_per_sqft', 'built_up_area','latitude','longitude']].mean().reset_index()

st.header('Price Per Sqft Map of Localities')
fig = px.scatter_map(
    group_df,
    lat="latitude",
    lon="longitude",
    color="price_per_sqft",
    size="built_up_area",
    color_continuous_scale=px.colors.sequential.Viridis,
    hover_name="locality",
    center={"lat": 18.5204, "lon": 73.8567},
    zoom=10,
    map_style='open-street-map',
    width=1200,height=700
)

st.plotly_chart(fig, width="stretch")
# st.dataframe(new_df)

st.header('Features Word Cloud')
wordcloud = WordCloud(
    width=1600,
    height=800,
    background_color='white',
    stopwords=set(['aditya','bavdhan','jspm','limit','mtrs','amanora','first']),
    collocations=False
).generate(feature_text)

plt.figure(figsize=(8, 8))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.tight_layout(pad=0)
st.pyplot(plt)

st.header('Area Vs Price')

property_type = st.selectbox('Select Property Type', ['flat', 'house'])
if property_type == 'house':

    fig1 = px.scatter(new_df[new_df['property_type'] == 'house'], x="built_up_area", y="price", color="bedRoom")

    # Show the plot
    st.plotly_chart(fig1, width="stretch")

else:
    fig2 = px.scatter(new_df[new_df['property_type'] == 'flat'], x="built_up_area", y="price", color="bedRoom")

    # Show the plot
    st.plotly_chart(fig2, width="stretch")


st.header('BHK Pie Chart')

locality_options = new_df['locality'].unique().tolist()
locality_options.insert(0, 'All Localities')
locality = st.selectbox('Select Locality', sorted(locality_options)) 

if locality == 'All Localities':
    fig3 = px.pie(new_df, names='bedRoom')
    # Show the plot
    st.plotly_chart(fig3, width="stretch")

else:
    fig3 = px.pie(new_df[new_df['locality'] == locality], names='bedRoom')

    # Show the plot
    st.plotly_chart(fig3, width="stretch")


st.header('Side by Side BHK Price Comparison')

temp_df = new_df[new_df['bedRoom'] <= 4 ]
# Create side-by-side boxplots of the total bill amounts by day
fig4 = px.box(temp_df, x='bedRoom', y='price')

# Show the plot
st.plotly_chart(fig4, width="stretch")


st.header('Side by Side Distplot for Property Types')

fig5 = plt.figure(figsize=(12, 6))
# sns.distplot(new_df[new_df['property_type'] == 'house']['price'], label='House')
# sns.distplot(new_df[new_df['property_type'] == 'flat']['price'], label='Flat')

sns.histplot(
    new_df[new_df['property_type'] == 'house']['price'],
    label='House',
    kde=True,
    stat='density'
)

sns.histplot(
    new_df[new_df['property_type'] == 'flat']['price'],
    label='Flat',
    kde=True,
    stat='density'
)

plt.legend()
st.pyplot(fig5)