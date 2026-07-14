import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

# Load environment variables
load_dotenv()

# Function to generate email
def generate_email(topic):

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.5
    )

    prompt = PromptTemplate(
        input_variables=["topic"],
        template="""
Write a professional email about the following topic.

Topic: {topic}

Email:
"""
    )

    final_prompt = prompt.format(topic=topic)

    response = llm.invoke(final_prompt)

    return response.content


# Streamlit UI
st.set_page_config(page_title="AI Email Generator")

st.header("📧 AI Email Generator using LangChain")

topic = st.text_input("Enter Email Topic")

submit = st.button("Generate Email")

if submit:

    if topic.strip():

        response = generate_email(topic)

        st.subheader("Generated Email")

        st.write(response)

    else:

        st.warning("Please enter an email topic.")