import pandas as pd

# Series = A Pandas 1-Dimensional labeled array that can hold any data type
#          Think of it like a single column in a spreadsheet (1-Dimensional)
# data = [100.1, 102.2, 104.3]
# data = ["A", "B", "C"]
# data = [True, False, True]
# data = [100, 102, 104]
data = [100, 102, 104, 200, 202]

# series = pd.Series(data, index=["apartment #1", "apartment #2", "apartment #3"])
series = pd.Series(data, index=["a", "b", "c", "d", "e"])

print(series[series >= 200])
# series.loc["c"] = 200
# print(series.loc["c"])
# print(series.iloc[2])
