import joblib
import pickle
import streamlit as st
import pandas as pd
import numpy as np
#save Logistic Model
reg = joblib.load('reg_model.pk1')
def main():
    st.title('Breast Cancer Diagnosis Prediction')
    #input feature variables
    radius_mean = st.number_input("radius mean", min_value=0.0)
    texture_mean = st.number_input("texture mean", min_value=0.0)
    perimeter_mean = st.number_input("perimeter mean", min_value=0.0)
    area_mean = st.number_input("area mean", min_value=0.0)
    smoothness_mean = st.number_input("smoothness mean", min_value=0.0)
    compactness_mean = st.number_input("compactness mean", min_value=0.0)
    concavity_mean = st.number_input("concavity mean", min_value=0.0)
    concave_points_mean = st.number_input("concave points mean", min_value=0.0)
    symmetry_mean = st.number_input("symmetry mean", min_value=0.0)
    fractal_dimension_mean = st.number_input("fractal dimension mean", min_value=0.0)
    radius_se = st.number_input("radius se", min_value=0.0)
    texture_se = st.number_input("texture se", min_value=0.0)
    perimeter_se = st.number_input("perimeter se", min_value=0.0)
    area_se = st.number_input("area se", min_value=0.0)
    smoothness_se = st.number_input("smoothness se", min_value=0.0)
    compactness_se = st.number_input("compactness se", min_value=0.0)
    concavity_se = st.number_input("concavity se", min_value=0.0)
    concave_points_se = st.number_input("concave points se", min_value=0.0)
    symmetry_se = st.number_input("symmetry se", min_value=0.0)
    fractal_dimension_se = st.number_input("fractal dimension se", min_value=0.0)
    radius_worst = st.number_input("radius worst", min_value=0.0)
    texture_worst= st.number_input("texture worst", min_value=0.0)
    perimeter_worst = st.number_input("perimeter worst", min_value=0.0)
    area_worst = st.number_input("area worst", min_value=0.0)
    smoothness_worst = st.number_input("smoothness worst", min_value=0.0)
    compactness_worst = st.number_input("compactness worst", min_value=0.0)
    concavity_worst = st.number_input("concavity worst", min_value=0.0)
    concave_points_worst = st.number_input("concave points worst", min_value=0.0)
    symmetry_worst = st.number_input("symmetry worst", min_value=0.0)
    fractal_dimension_worst = st.number_input("fractal dimension worst", min_value=0.0)
    
    # Add all required features in correct order
    input_data = np.array([[radius_mean, texture_mean, perimeter_mean, area_mean, smoothness_mean, compactness_mean, concavity_mean, 
                        concave_points_mean, symmetry_mean, fractal_dimension_mean, radius_se, texture_se, perimeter_se, area_se,
                        smoothness_se, compactness_se, concavity_se, concave_points_se, symmetry_se, fractal_dimension_se, radius_worst, 
                        texture_worst, perimeter_worst, area_worst, smoothness_worst, compactness_worst, concavity_worst, 
                        concave_points_worst, symmetry_worst, fractal_dimension_worst]])
# Make predictions
    # Make predictions
    if st.button('Predict'):
        prediction = model.predict(input_data)
        if prediction[0] == 1:
            st.error('⚠️ Prediction: Malignant Tumor')
        else:
            st.success('✅ Prediction: Benign Tumor')

if __name__ == '__main__':
    main()
    