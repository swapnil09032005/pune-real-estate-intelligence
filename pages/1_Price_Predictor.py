import streamlit as st 
import pickle
import joblib
import pandas as pd
import numpy as np
st.set_page_config(page_title= 'Page 1', page_icon = '❣️' )

# property_type	bedRoom	bathroom	balcony	agePossession	
# furnishDetails	locality	built_up_area	luxury_category	floor_category	

with open('df.pkl','rb') as file:
    df = pickle.load(file)

pipeline = joblib.load('pipeline.joblib')

# st.dataframe(df)

st.header('Enter Your Inputs :')

# property_type
property_type = st.selectbox('Property Type', df['property_type'].unique()) 

# bedRoom
bedRoom = int(st.selectbox('Number of Bedrooms', df['bedRoom'].unique()))

# bathroom
bathroom = int(st.selectbox('Number of Bathrooms', df['bathroom'].unique()))

# balcony
balcony = int(st.selectbox('Number of Balconies', df['balcony'].unique()))

# agePossession
property_age = st.selectbox('Property Age', df['agePossession'].unique())

# furnishDetails
furnishing_type = st.selectbox('Furnishing Type', df['furnishDetails'].unique())

# locality
locality = st.selectbox('Locality', sorted(df['locality'].unique().tolist()))

# built_up_area
built_up_area = float(st.number_input('Built Up Area (in sq. ft.)', min_value=0))


# luxury_category
luxury_category = st.selectbox('Luxury Category', df['luxury_category'].unique())

# floor_category
floor_category = st.selectbox('Floor Category', df['floor_category'].unique())


if st.button('Predict'):

    # form a dataframe
    data = [[property_type, bedRoom, bathroom, balcony, property_age, furnishing_type, locality, built_up_area, luxury_category, floor_category]]
    columns = ['property_type', 'bedRoom', 'bathroom', 'balcony', 'agePossession', 'furnishDetails', 'locality', 'built_up_area', 'luxury_category', 'floor_category']
    df_input = pd.DataFrame(data, columns=columns)
    # predict
    base_price = np.expm1(pipeline.predict(df_input)[0])
    low = base_price - 0.15
    high = base_price + 0.15
    # low = base_price - 0.30
    # high = base_price + 0.30
    # display
    st.success(f'Predicted Price Range: ₹ {low:.2f} Cr - ₹ {high:.2f} Cr')

    # st.text(df['locality'].unique().tolist())