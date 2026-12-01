"""Notebook'lar arasında ortak kullanılan tanımlar."""
import pandas as pd

# Ürün satışı olmayan stok kodları: kargo, ücret, düzeltme, indirim kayıtları
URUN_DISI = ["POST", "DOT", "M", "C2", "D", "S", "B",
             "BANK CHARGES", "ADJUST", "AMAZONFEE", "CRUK"]


def urun_disi_mi(stock_code: pd.Series) -> pd.Series:
    """Stok kodu ürün satışı değilse True döndürür."""
    return stock_code.isin(URUN_DISI) | stock_code.str.match(r"^(gift_|TEST)")