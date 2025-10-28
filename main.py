# with open("weather_data.csv") as weather_file:
#     lines = weather_file.readlines()
#
# print(lines)

# import csv
#
# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     temperatures = []
#
#     for row in data:
#         print(row)
#
#         if row[1] != "temp":
#             temperatures.append(int(row[1]))
#
#     print(temperatures)


import pandas

data = pandas.read_csv("weather_data.csv")
print(data)

print("------------------getting data in columns------------------------------------")
print(data["temp"])
print(data.temp)

print("------------------conversion to dict and list-------------------------------------")
data_dict = data.to_dict()
print(data_dict)

temp_list = data["temp"].to_list()
print(temp_list)


print("------------------- mean and avg -------------------------")

temp_avg = sum(temp_list) / len(temp_list)
print(temp_avg)

print(data["temp"].mean())
print(data["temp"].max())


print("-------------------get data in row ------------------------")
print(data[data.day == "Monday"])
print(data[data.temp == data.temp.max()])


print("--------------- create dataframe from scratch ------------------")
new_dict = {
    "students": ["Sowmini", "Ashwath", "Kalpana"],
    "scores": [76, 56, 65]
}
new_data = pandas.DataFrame(new_dict)
print(new_data)
print(type(new_data))
new_data.to_csv("new_data.csv")