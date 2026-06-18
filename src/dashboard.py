import streamlit as st
import yfinance as yf
import pandas as pd

# Sidebar
st.sidebar.title("📈 Stock Analyzer")

st.sidebar.info(
    """
    Enter a stock symbol such as:

    INFY.NS
    TCS.NS
    RELIANCE.NS
    HDFCBANK.NS
    """
)

# Main Title
st.title("📈 Stock Market Analyzer")

ticker = st.text_input("Enter Stock Symbol", "INFY.NS")

if st.button("Analyze Stock"):

    try:
        stock = yf.Ticker(ticker)

        df = stock.history(period="1y")

        if df.empty:
            st.error("Invalid Stock Symbol!")

        else:

            # Calculate Moving Average
            df["MA20"] = df["Close"].rolling(window=20).mean()
            df["MA50"] = df["Close"].rolling(window=50).mean()

            latest_close = df["Close"].iloc[-1]
            latest_ma20 = df["MA20"].iloc[-1]
            latest_ma50 = df["MA50"].iloc[-1]

            st.success("Data Loaded Successfully!")

            st.subheader("📊 Stock Analysis")

            # Metrics
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Close Price", f"₹{latest_close:.2f}")

            with col2:
                st.metric("MA20", f"₹{latest_ma20:.2f}")

            with col3:
                st.metric("MA50", f"₹{latest_ma50:.2f}")

            # Buy/Sell Signal
            if latest_close > latest_ma20:
                signal = "BUY"
                st.success("🟢 BUY SIGNAL")

            elif latest_close < latest_ma20:
                signal = "SELL"
                st.error("🔴 SELL SIGNAL")

            else:
                signal = "HOLD"
                st.warning("🟡 HOLD SIGNAL")
            st.subheader("📊 Trend Analysis")

            if latest_ma20 > latest_ma50:
                st.success("🟢 Golden Cross Detected (Bullish Trend)")

            elif latest_ma20 < latest_ma50:
                st.error("🔴 Death Cross Detected (Bearish Trend)")

            else:
                st.warning("🟡 Neutral Trend")

            # Report Content
            report = f"""
STOCK ANALYSIS REPORT
=====================

Stock: {ticker}

Latest Close Price: ₹{latest_close:.2f}

20-Day MA: ₹{latest_ma20:.2f}

Signal: {signal}
"""

            # Download Button
            st.download_button(
                label="📥 Download Report",
                data=report,
                file_name=f"{ticker}_report.txt",
                mime="text/plain"
            )

            # Last 5 Records
            st.subheader("📋 Last 5 Records")
            st.dataframe(df.tail())

            # Chart
            chart_data = df[["Close", "MA20", "MA50"]]

            st.subheader("📈 Stock Price vs MA20")
            st.line_chart(chart_data)

    except Exception as e:
        st.error(f"Error: {e}")