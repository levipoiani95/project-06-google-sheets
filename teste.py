import streamlit as st
import pandas as pd
import altair as alt


# Sample data in long format (preferred by Altair)
dataX = pd.DataFrame({
    'Category_X': ['A', 'A', 'B', 'B', 'C', 'C'],
    'Category_Color': ['Part 1', 'Part 2', 'Part 1', 'Part 2', 'Part 1', 'Part 2'],
    'Value': [10, 15, 20, 5, 12, 18]
})

st.write("### Simple Stacked Bar Chart")
st.dataframe(dataX) # Display the raw data

# Create the Altair chart object
chartX = alt.Chart(dataX).mark_bar().encode(
    # X-axis: The main category for each bar
    x=alt.X('Category_X:N', title='Main Category'), 
    
    # Y-axis: The quantitative value (summing automatically for stacking)
    y=alt.Y('Value:Q', title='Sum of Value'), 
    
    # Color: The sub-category to stack within each bar
    color=alt.Color('Category_Color:N', title='Sub Category'),
    
    # Tooltip for interactivity
    tooltip=['Category_X', 'Category_Color', 'Value']
).properties(
    title='Stacked Bar Chart Example'
)

# Display the chart in Streamlit
st.altair_chart(chartX, use_container_width=True)
