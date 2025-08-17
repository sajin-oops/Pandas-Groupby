import pandas as pd
data = {
    'Region':['North','South','North','West','South'],
    'Sales':[100,200,708,200,550]
}
df = pd.DataFrame(data)
regional_sales = df.groupby('Region')['Sales'].sum()
print(regional_sales)

'''
O/P

Region
North    808
South    750
West     200
Name: Sales, dtype: int64

'''