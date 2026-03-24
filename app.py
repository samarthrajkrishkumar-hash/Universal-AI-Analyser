import streamlit as st
import yfinance as yf
import pandas_ta as ta
from sklearn.ensemble import RandomForestRegressor

st.set_page_config(page_title="Universal AI Terminal", layout="wide")
st.title("🤖 Universal AI Market Analyser")

# Universal search bar
search_query = st.sidebar.text_input("Search (Stock, Index, MF, ETF)", "^NSEI")

# Data fetch karna
data = yf.download(search_query, period="1y", interval="1d")

if not data.empty:
    st.header(f"Price Chart: {search_query}")
    st.line_chart(data['Close'])
    
    # Technical Indicators
    data['RSI'] = ta.rsi(data['Close'], length=14)
    data['EMA_20'] = ta.ema(data['Close'], length=20)
    
    # AI Prediction Logic
    df_ai = data[['Close', 'RSI', 'EMA_20']].dropna()
    X = df_ai[['RSI', 'EMA_20']]
    y = df_ai['Close']
    model = RandomForestRegressor(n_estimators=100)
    model.fit(X, y)
    
    prediction = model.predict(X.tail(1))[0]
    last_price = data['Close'].iloc[-1]
    
    # AI Verdict
    st.subheader("🤖 AI Analysis Result")
    if prediction > last_price:
        st.success(f"Bullish Trend! Predicted Target: ₹{prediction:.2f}")
    else:
        st.warning(f"Bearish Trend! Predicted Support: ₹{prediction:.2f}")
    
    st.info(f"Recommended Stop Loss (2%): ₹{last_price * 0.98:.2f}")
else:
    st.error("Data nahi mila. Please check symbol (e.g., SBIN.NS or ^NSEI)")
  
