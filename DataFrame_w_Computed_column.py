import pandas as pd

data = {
    "A": [1,2,2,3],
    "B": [3.1, 4.2, 5.3, 6.4],
    "C": [800, 150, 400, 210]
}

data_frame = pd.DataFrame(data)

data_frame["A_times_B"] = data_frame["A"] * data_frame["B"]

print(data_frame)