import streamlit as st

# Absolute minimal app
def main():
    st.set_page_config(
        page_title="Env Justice",
        page_icon="🌍",
        layout="wide"
    )
    
    st.title("🌍 Environmental Justice Analysis")
    st.write("NTCC Project: Pollution & Court Analysis")
    
    # Simple content that should definitely work
    st.success("✅ Streamlit is working!")
    st.info("This is a test message")
    st.warning("This is a warning")
    st.error("This is an error")
    
    # Simple data
    import pandas as pd
    data = pd.DataFrame({
        'City': ['Delhi', 'Mumbai'],
        'Pollution': [45, 38]
    })
    st.dataframe(data)
    
    st.balloons()

if __name__ == "__main__":
    main()