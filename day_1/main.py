#!/usr/bin/python3
import collections

import numpy as np
import pandas as pd

if __name__ == "__main__":
    raw_data = np.loadtxt('./input.txt')
    count = collections.Counter(raw_data)

    data = pd.DataFrame.from_dict(count, orient="index")
    max_keys = data.nlargest(3,0)
    min_keys = data.nsmallest(3,0)
    max_product = 1
    min_product = 1
    for v in max_keys.index:
        max_product = max_product * int(v)
    for v in min_keys.index:
        min_product = min_product * int(v)
    print(max_product)
    print(min_product)


