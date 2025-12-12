#3
import streamlit as st 
import PyPDF2
import io
import os
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
st.set_page_config(page_title="AI RESUME ANALYZER" , page_icon ="📃",layout = "centered")
st.title("AI resume powered ")
st.markdown("upload your resume and get ai powered feedback tailored to your needs!")

GROQ_API_KEY = os.getenv("GRQO_API_KEY")
uploaded_file = st.file_uploader('Upload your resume (pdf or txt)',type=["pdf","txt"])
job_role = st.text_input("enter the job role you're targetting (optional)")

analyze = st.button("Analyze my resume") #as soon as it become True

def extract_text_from_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text =""
    for page in pdf_reader.pages:
        text+=page.extract_text()+"\n"
    return text

def extract_text_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
    return uploaded_file.read().decode("utf-8")


if analyze and uploaded_file:
    try:
        file_content = extract_text_from_file(uploaded_file)
        if not file_content.strip():
            st.error("file doesnt have any content...")
            st.stop()
        prompt=f"""Please anal ze this resume and provide constructive feedback.
                  Focus on the following aspects:
                  1.Content larity and impact
                  2.Skills presentation
                  3.Experience descriptions
                  4.Specific improvements for{job_role if job_role else 'general job applications.'}

        Resume content:
        {file_content}

        Please provide your analysis in a clear, structured format with specific recommenddaions."""
        client = Groq(api_key=GROQ_API_KEY)
        response = client.chat.completions.create(
            messages=[
        {
            "role": "system",
            "content": "You are an expert resume reviewer with years of experience in HR and recruitment.",
        },
        {
            "role": "user",
            "content": prompt,
        }
    ],
    model="llama-3.3-70b-versatile",
    temperature = 0.7,
    max_tokens  = 1000
)
        st.markdown("### Analysis results")
        st.markdown(response.choices[0].message.content)
    except Exception as e:
        st.error(f"An error occured:{str(e)}")
        
        
       