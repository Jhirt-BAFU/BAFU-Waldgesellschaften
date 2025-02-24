import pandas as pd

dataframe = pd.read_csv("./mfm-u_limits/UBD010701_Luft_y_2003_2021_NO_NO2-uMYiSrDlCoWkW9kHeu9qv.csv", sep=";", encoding="ISO-8859-1")

dataframe = dataframe[["Station","Messparameter","Jahr","Wert"]]

dataframe.to_csv("./mfm-u_limits/data.csv", sep=",", index=False)