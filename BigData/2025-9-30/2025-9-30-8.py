import pandas as pd
import numpy
college = pd.read_csv("./BigData/2025-9-30/college.csv")
different_cols = ['RELAFFIL', 'SATMTMID', 'CURROPER', 'INSTNM', 'STABBR']
col2 = college.loc[:, different_cols]
col2.head()
print(col2.dtypes)
original_mem = col2.memory_usage(deep=True)
print(original_mem)
col2['RELAFFIL'] = col2['RELAFFIL'].astype(numpy.int8)