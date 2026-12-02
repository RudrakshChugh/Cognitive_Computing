# Rudraksh Chugh - 1024170133
# Set - 2

import pandas as pd
import numpy as np

event_A = ["Amit","Neha","Raj","Priya","karan"]
event_B = ["Neha","Raj","Meera"]
event_C = ["Amit","Priya","Meera","karan"]

# Question 1
set_A = set(event_A)
set_B = set(event_B)
set_C = set(event_C)

# Question 2
unique = set_A.union(set_B, set_C)

#Question 3
event_count = {
    "Event A": len(set_A),
    "Event B": len(set_B),
    "Event C": len(set_C)
}

#Question 4
df = pd.DataFrame({
    "Name": ["Event A", "Event B", "Event C"],
    "Count": [len(set_A), len(set_B), len(set_C)]
})

#Question 5
max_count = df["Count"].max()
print(df[df["Count"] == max_count])