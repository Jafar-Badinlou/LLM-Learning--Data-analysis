import streamlit as st
import pandas as pd 



st.set_page_config(
    page_title = "Ask Your CSV",
    page_icon = "📊",
    layout = "wide"
)

st.title("📊 Ask Your CSV")

st.markdown('Upload your data and ask questions in plain English')

# Sidebar for file upload
with st.sidebar:
    st.header('📂 Data Upload')
    uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

    if uploaded_file:
        try:
            df = pd.read_CSV(uploaded_file)
            st.success(f"✅ Loaded {df.shape[0]} rows ❎ {df.shape[1]} columns")


            # Data Preview
            with st.expander("Preview Data"):
                st.dataframe(df.head())

            # Basic Stats
            with st.expander("Preview Data"):
                col1,col2 = st.columns(2)
                with col1:
                    st.metric("Total Rows", df.shape[0])
                    st.metric("Total columns", df.shape[1])
                with col2:
                    st.metric("Memory Usage", f"{df.memory_usage().sum() / 1024}")
                    st.metric("Missing Values", df.isnull().sum().sum())
        except Exception as e:
            st.error(f"Error reading file: {str(e)}")
            st.info("Please make sure your file is a valid CSV format.")
    else:
        st.info("👆 Upload a CSV file to start analyzing")




