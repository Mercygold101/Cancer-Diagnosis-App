# Breast Cancer Diagnosis App
This Streamlit app predicts whether a breast tumor is **Benign** or **Malignant** based on user-provided tumor characteristics.  
It uses a pre-trained **Logistic Regression model** saved with `joblib`
## Project Structure
cancerapp.py — Main Streamlit app script

reg_model.pk1 — Trained model file

requirements.txt — Python dependencies

README.md — Project documentation

### Running the App Locally
1.Clone this repository (or download the project folder):
  ```
   git clone https://github.com/yourusername/yourrepo.git
cd yourrepo  
  ```
2.Install dependencies:
 ```bash
pip install -r requirements.txt
 ```
3.Run the app:
  ```
streamlit run cancerapp.py
 ```
4.Open your browser and go to: http://localhost:8501
   
### Deployment
This app can be deployed for free on Streamlit Community Cloud:

Push your code and model file to a public GitHub repository.

Sign in to Streamlit Community Cloud with GitHub.

Select your repository and choose cancerapp.py as the app script.

### Dependencies
streamlit

joblib

pandas

numpy

scikit-learn

### License
This model can be used in hospitals or diagnostic centers to help detect breast cancer earlier and more accurately, supporting clinicians and radiologists in decision-making.




