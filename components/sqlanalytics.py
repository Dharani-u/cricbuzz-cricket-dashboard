import streamlit as st
import pymysql
import pandas as pd
from typing import Tuple
from components.questions import QUESTIONS, get_question_list
from config import DB_CONFIG



# Database connection function
def get_database_connection():
    """
    Create and return a MySQL database connection.
    Update the connection parameters according to your database configuration.
    """
    try:
        connection = pymysql.connect(
            host=DB_CONFIG["host"],
            user=DB_CONFIG["user"],
            password=DB_CONFIG["password"],
            database=DB_CONFIG["database"],
            charset=DB_CONFIG["charset"],
            cursorclass=pymysql.cursors.DictCursor
        )
        return connection
    except Exception as e:
        st.error(f"Database connection failed: {str(e)}")
        return None


def execute_query(query: str) -> Tuple[pd.DataFrame, str]:
    """
    Execute the SQL query and return results as a pandas DataFrame.
    
    Args:
        query: SQL query string to execute
        
    Returns:
        Tuple of (DataFrame, error_message)
    """
    connection = None
    try:
        connection = get_database_connection()
        if connection is None:
            return pd.DataFrame(), "Failed to connect to database"
        
        with connection.cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()
            
            if results:
                df = pd.DataFrame(results)
                return df, ""
            else:
                return pd.DataFrame(), "No results found"
    
    except Exception as e:
        return pd.DataFrame(), f"Query execution error: {str(e)}"
    
    finally:
        if connection:
            connection.close()



def render_query_results(df: pd.DataFrame, question_num: int):
    """
    Render the query results section.
    
    Args:
        df: DataFrame containing query results
        question_num: Question number for file naming
    """
    st.success(f"✅ Query executed successfully! Found {len(df)} records.")
    
    # Display results
    st.markdown("### 📊 Query Results")
    st.dataframe(df, use_container_width=True)
    
    
    # Download button
    csv = df.to_csv(index=False)
    st.download_button(
        label="📥 Download Results as CSV",
        data=csv,
        file_name=f"cricket_query_{question_num}_results.csv",
        mime="text/csv",
    )




def render_sql_analytics_page():
    """Main application function."""
   
    
    # Main content
    st.header("📝 Database Query Questions")
    st.markdown("**Select a question to analyze:**")
    
    # Question selector
    question_options = get_question_list()
    selected_option = st.selectbox(
        "Select a question to analyze:",
        options=question_options,
        label_visibility="collapsed"
    )
    
    # Extract question number
    question_num = int(selected_option.split(".")[0])
    question_data = QUESTIONS[question_num]
    
    # Display selected question
    st.markdown(f"### {question_num}. {question_data['question']}")
    
    # View SQL Query (expandable)
    with st.expander("🔍 View SQL Query"):
        st.code(question_data['query'], language='sql')
    
    # Execute Query Button
    col1, col2, col3 = st.columns([1, 2, 3])
    with col1:
        execute_button = st.button("🚀 Execute Query", type="primary", use_container_width=True)
    
    
    # Execute query and display results
    if execute_button:
        with st.spinner("Executing query..."):
            df, error = execute_query(question_data['query'])
            
            if error:
                st.error(f"❌ Error: {error}")
            elif df.empty:
                st.warning("⚠️ No results found for this query.")
            else:
                render_query_results(df, question_num)
    

if __name__ == "__main__":
    render_sql_analytics_page()