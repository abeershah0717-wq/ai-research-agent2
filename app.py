import streamlit as st

from research_agent import write_report
from search_tool import format_results, search_web

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("AI Research Agent")
st.write("Enter a topic. The agent searches the web and writes a report.")

# The key is stored in Streamlit's "Secrets", never in your code
try:
    api_key = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError):
    st.error("GROQ_API_KEY is missing. Add it in your app's Settings > Secrets.")
    st.stop()

topic = st.text_input("Research topic", placeholder="Solar energy in Pakistan")

if st.button("Generate report", type="primary"):
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        st.session_state.pop("report", None)
        try:
            with st.spinner("Searching the web..."):
                results = search_web(topic.strip())
            if not results:
                st.warning("No search results. Try different words.")
            else:
                with st.spinner("Writing your report..."):
                    st.session_state.report = write_report(
                        topic.strip(), format_results(results), api_key
                    )
        except Exception as error:
            st.error(f"Something went wrong: {error}")

# session_state keeps the report on screen after you click Download
if "report" in st.session_state:
    st.markdown(st.session_state.report)
    st.download_button(
        "Download report",
        st.session_state.report,
        file_name="research_report.md",
        mime="text/markdown",
    )
