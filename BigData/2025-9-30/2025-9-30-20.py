from collections import OrderedDict
import pandas as pd
table = OrderedDict((
("Item",['Item0','Item0','Item1','Item1']),
("CType",['Gold','Bronze','Gold','Silver']),
("USD",['1$','2$','3$','4$']),
("EU",['1€','2€','3€','4€'])))
d = pd.DataFrame(table)
p = d.pivot(index='Item', columns='CType', values='USD') #pivot是DataFrame的方法 用來重塑資料
print(p)
p = d.pivot(index='Item', columns='CType')
print(p)

print("-----------------------------------------")


table = OrderedDict((
('Item',['Item0','Item0','Item0','Item1']),
('CType',['Gold','Bronze','Gold','Silver']),
('USD',[1,2,3,4]),
('EU',[1.1,2.2,3.3,4.4])
))
d = pd.DataFrame(table)
p=d.pivot_table(index='Item',columns='CType',values='USD', aggfunc='sum', fill_value='NaN')
print(p)

