import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt
import seaborn as sns

st.title("Mi primera app en línea")

ticker = st.text_input("Ingrese el símbolo del Ticker", value="PLTR")

if ticker:
    data = yf.download(ticker, period="1y")
    st.write(f"Datos de {ticker}:")
    st.dataframe(data.tail())

    fig, ax = plt.subplots()
    ax.plot(data.index, data["Close"], label="Precio de Cierre", color="blue")
    ax.set_ylabel(f"Precio de cierre de {ticker} - Último año")
    ax.set_xlabel("Fecha")
    ax.set_title(f"Precio (USD)")
    ax.legend()
    st.pyplot(fig)