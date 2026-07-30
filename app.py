import streamlit as st
import tempfile
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.output_parsers import StrOutputParser

groq_api_key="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"
model=ChatGroq(model='llama-3.3-70b-versatile',groq_api_key=groq_api_key)

prompt=ChatPromptTemplate.from_messages(
    [
        ("system","You are a text summarizer; summarize the following text using only facts directly mentioned within it, without adding any outside information"),
        ("user","{doc}")
    ]
)

parser=StrOutputParser()

chain=prompt|model|parser

def summarize(doc):
    return chain.invoke({"doc":doc})

st.title("Document summarizing")
uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type="pdf"
)

if uploaded_file is not None:
    st.success("PDF uploaded successfully!")
    st.write(uploaded_file.name)
    with tempfile.NamedTemporaryFile(delete=False,suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.getbuffer())
        pdf_path=tmp_file.name
    loader=loader=PyPDFLoader(pdf_path)
    doc=loader.load()
    if st.button("summarize"):
        with st.spinner("Summarizing document..."):
            summary=summarize(doc)
        st.success("Summary completed!")
        st.text_area(
            "summary",
            value=summary,
            height=300
        )

