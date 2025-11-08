import pandas as pd

"""
Series = A pandas 1-Dimensional labeled array that can hold any data type
    think of it like a single column in a spreadsheet(1-Dimensional)
    
    int64 = 64 bit integer
    float64 = 64 bit float
    object = for STR data
    bool = for boolean data
"""

# INTEGER

# data = [100, 102, 104, 106]
# series = pd.Series(data)
# print(series)


# FLOAT

# data = [100.2, 102.3, 104, 106]
# series = pd.Series(data)
# print(series)

# STR

# data = ["100.2"," 102.3", '104'," 106"]
# series = pd.Series(data)
# print(series)

# BOOL

# data = [True, False, False, True]
# series = pd.Series(data)
# print(series)


# ADDING INDEX

# data = [100, 102, 104, 106]
# series = pd.Series(data, index=['a', 'b', 'c', 'd'])
# print(series)
# print(series['a'])  # --> 100
# print(series.loc['a'])  # --> 100


# EDIT

# data = [100, 102, 104, 106]
# series = pd.Series(data, index=['a', 'b', 'c', 'd'])
# series['c'] = 200
# series.loc['d'] = 250  # --> loc = location by label
# print(series)


"""
whats the diffrence between  

series['c'] = 200 
series.loc['d'] = 250

?

it`s nothing. :)
"""

# integer location -- > iloc
#
# data = [100, 102, 104, 106]
# series = pd.Series(data, index=['a', 'b', 'c', 'd'])
#
# print(series.iloc[0])  # --> 100
# print(series.iloc[2])  # -->104
# print(series.iloc[-1])  # --> 106
# print(series.iloc[4])  #single positional indexer is out-of-bounds


# filter by value

# data = [100, 102, 104, 106, 200, 202, 204]
# series = pd.Series(data, index=['a', 'b', 'c', 'd', "e", "f", "g"])
#
# print(series[series < 200])
"""
# [series >= 200] its the condition. it says that from series bring the values that are bigger or equal to 200. 
e    200
f    202
g    204
dtype: int64

[series < 200]
a    100
b    102
c    104
d    106
dtype: int64
"""


# calories = {"Day 1": 1750, "Day 2": 2100, "Day 3": 1700}
# series = pd.Series(calories)

# print(series.loc["Day 1"])
# print(series.loc["Day 2"])
# print(series.loc["Day 3"])


# series.loc["Day 3"] += 500
# print(series.loc["Day 3"])
# print(series)

# print(series[series >= 2000])