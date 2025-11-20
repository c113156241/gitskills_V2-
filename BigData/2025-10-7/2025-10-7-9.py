import pandas as pd
import numpy as np
usecol_func = lambda x: 'UGDS_' in x or x == 'INSTNM'
college2 = pd.read_csv('BigData/2025-10-7/college.csv', usecols=usecol_func)
college_melted = college2.melt(id_vars='INSTNM',
                               var_name='Race',
                               value_name='Percentage')
print(college_melted)
melted_inv = college_melted.pivot(index='INSTNM', columns='Race', values='Percentage')# 透過 pivot 還原為寬格式
print(melted_inv)






