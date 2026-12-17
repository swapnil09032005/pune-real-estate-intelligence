import streamlit as st 
import pickle
import pandas as pd
import numpy as np
st.set_page_config(page_title= 'Recommendation System', page_icon = '🔎' )

@st.cache_resource
def load_recommendation_data():

    location_df = pickle.load(
        open('datasets/location_df.pkl', 'rb')
    )

    cosine_sim_matrix = pickle.load(
        open('datasets/cosine_sim_combined.pkl', 'rb')
    )

    return location_df, cosine_sim_matrix


location_df, cosine_sim_matrix = load_recommendation_data()


def recommend_properties_with_scores(property_name, top_n=10):



    # Case-insensitive property name matching
    property_names = location_df.index

    matched_indices = [
        i for i, name in enumerate(property_names)
        if str(name).strip().casefold() == str(property_name).strip().casefold()
    ]

    if len(matched_indices) == 0:
        raise ValueError("Property name not found.")

    if len(matched_indices) > 1:
        raise ValueError("Duplicate property names found. Use a unique identifier.")

    property_index = matched_indices[0]

    sim_scores = list(enumerate(cosine_sim_matrix[property_index]))

    sorted_scores = sorted(
        sim_scores,
        key=lambda x: x[1],
        reverse=True
    )

    sorted_scores = [
        item for item in sorted_scores
        if item[0] != property_index
    ]

    top_results = sorted_scores[:top_n]

    recommendations_df = pd.DataFrame({
        "PropertyName": [
            property_names[i] for i, score in top_results
        ],
        "SimilarityScore": [
            score for i, score in top_results
        ]
    })

    return recommendations_df



# st.dataframe(location_df)

st.title('Recommendation System Of Society')

selected_society = st.selectbox(
    'Select Society',
    sorted(
        location_df.index.to_list(),
        key=lambda x: (
            not str(x).strip()[0].isalpha(),
            str(x).casefold()
        )
    )
)

if st.button('Recommend'):

    recommendations_df = recommend_properties_with_scores(
        selected_society,
        top_n=10
    )

    st.write('Top 10 Recommended Properties:')
    st.dataframe(recommendations_df)






