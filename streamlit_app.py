import streamlit as st
import tensorflow as tf
import tensorflow_hub as hub
import tensorflow_text 

# Load model
model = tf.keras.models.load_model('saved_model', custom_objects={'KerasLayer': hub.KerasLayer})

st.title("Spam or Not Spam Classifier")

user_input = st.text_area("Enter a message:")

if st.button("Predict"):
    if user_input:
        prediction = model.predict([user_input])[0][0]
        result = "Spam" if prediction > 0.5 else "Not Spam"
        st.write(f"Prediction: **{result}** (Confidence: {prediction:.2f})")
    else:
        st.write("Please enter a message.")