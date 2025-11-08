import pandas as pd

"""
DataFrame = A tabular data structure with rows AND columns. (2 Dimensional)
            Similar to Excel spreadsheet
"""

# data = {"Name": ["Spongebob", "Patrik", "Squidward"],
#         "Age": [30, 35, 40]
#         }
# df = pd.DataFrame(data, index=["EMP 1", "EMP 2", "EMP 3"])
# print(df)
# print(df.loc['EMP 1'])
# print(df.iloc[1])


# Add a new column

# data = {"Name": ["Spongebob", "Patrik", "Squidward"],
#         "Age": [30, 35, 40]
#         }
# df = pd.DataFrame(data, index=["EMP 1", "EMP 2", "EMP 3"])
# df['Job'] = ["Cook", "N/A", "Cashier"]
# print(df)

# Add a new row

# new_row = pd.DataFrame([{"Name": "Sandy", "Age": 28, "Job": "Engineer"}],
#                        index=["EMP 4"])
# df = pd.concat([df, new_row])
# print(df)

# Add new rows

# new_rows = pd.DataFrame([
#     {"Name": "Sandy", "Age": 28, "Job": "Engineer"},
#     {"Name": "Arsham", "Age": 22, "Job": "Manager"},
#     {"Name": "Reza", "Age": 55, "Job": "Ai Engineer"},
#     {"Name": "Ali", "Age": 30, "Job": "Engineer"}
#                         ],
#                        index=["EMP 4", "EMP 5", "EMP 6", "EMP 7"])
# df = pd.concat([df, new_rows])
# print(df)