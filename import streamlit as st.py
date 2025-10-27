import streamlit as st
import google.generativeai  
from PIL import Image

genai.configure(api_key='AIzaSyC7NT8POQcdBclMLO3yqIGaS3-a8mskPqY')
def get_response(inputt, image):
    model = genai.GenerativeModel('gemini-pro-vision')
    if inputt !="":
       response = model.generate_content([inputt,image])
    else:
     response = model.generate_content(image)
    return response.text
st.header("Minor Project")
inputt=st.text_input("inputt promt",key='inputt')
upload_file = st.file_uploader("choose your file",type=['jpg','jpeg','png'])
image=''
if upload_file is not None:
    image = Image.open(upload_file)
    st.image(image,caption='upoaded_image',use_column_width=True)
    submit = st.button('ask')
    if submit:
        response = get_response(inputt, image)