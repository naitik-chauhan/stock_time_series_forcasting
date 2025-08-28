import streamlit as st, pandas as pd, plotly.express as px, os
st.set_page_config(page_title="Stock Forecast Demo", layout="wide")
st.title("📈 Stock Time Series Forecasting — Demo (sample data)")
ticker = st.text_input("Ticker", value="TCS.NS")
clean = os.path.join("data","processed", f"{ticker}_clean.csv")
if os.path.exists(clean):
    df = pd.read_csv(clean)
    df.rename(columns={df.columns[0]:"Date"}, inplace=True)
    fig = px.line(df, x="Date", y="Close", title=f"{ticker} Close Price (sample)")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Processed CSV not found. Use included sample data or run preprocessing scripts.")