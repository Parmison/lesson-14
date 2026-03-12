import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

#loading data

data = pd.read_csv("/Users/parmisazizi/Downloads/Coding Documents/Data sience/__pycache__/covid_data.csv")

#basics

print(data.head())

data = data[["Province_State","Country_Region","Last_Update","Lat","Long_","Confirmed","Recovered","Deaths","Active"]]
data.columns = ("PS","CR","LU","Lat","Long","Conf","Rec","Dead","Active")
data["PS"].fillna(value = "", inplace = True)

#analysis

topstates_us = data["CR"] == "US"
topstates_us =  data[topstates_us].nlargest(5,"Conf")

topstates_brazil = data["CR"] == "Brazil"
topstatess_brazil = data[topstates_brazil].nlargest(5,"Conf")

# figure1 = go.Figure(data = [
#     go.Bar(name = "Confirmed cases", x = topstates_us["Conf"], y = topstates_us["PS"], orientation = "h"),
#     go.Bar(name = "Deaths", x = topstates_us["Dead"], y = topstates_us["PS"], orientation = "h")
# ])

# figure1.update_layout(title = "Most affecetd states in the US", height = 600)
# figure1.write_html("COVIDinUSstates.html", auto_open = True)

figure2 = go.Figure(data = [
    go.Bar(name = "Recovered cases", x = topstates_brazil["PS"], y = topstates_brazil["Rec"]),
    go.Bar(name = "Confirmed cases", x = topstates_brazil["PS"], y = topstates_brazil["Conf"]),
    go.Bar(name = "Deaths", x = topstates_brazil["PS"], y = topstates_brazil["Dead"])
])

figure2.update_layout(title = "Most affecetd states in Brazil", barmode = "stack", height = 600)
figure2.write_html("COVIDinBrazilstates.html", auto_open = True)