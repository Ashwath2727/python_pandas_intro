import pandas as pd

squirrel_data = pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
colour_data = squirrel_data.groupby("Primary Fur Color").count()
print(colour_data.X)
print(type(colour_data.X))

colour_data.X.to_csv("squirrel_data.csv")
