import pandas as pd
import os
#import matplotlib.pyplot as plt 
#file_path = 'C:\Users\LSC\Desktop\SEC Analysis\population_year&State.xls' 
df1 = pd.read_excel("C:\\Users\\LSC\Desktop\\SEC_Analysis\\.ipynb_checkpoints\\population_year_State.xls")
df2 = pd.read_excel("C:\\Users\\LSC\Desktop\\SEC_Analysis\\.ipynb_checkpoints\\school_enrollment.xls")
df3 = pd.read_excel("C:\\Users\\LSC\Desktop\\SEC_Analysis\\.ipynb_checkpoints\\crime2020_StateAndGender.xls")
df3a = pd.read_excel("C:\\Users\\LSC\Desktop\\SEC_Analysis\\.ipynb_checkpoints\\crime2019_StateAndGender.xls")
df4a = pd.merge(df1, df2, how = 'outer' ,on=['India_State_UT'])
df4b = pd.merge(df3, df2, how = 'outer' ,on=['India_State_UT'])
df5a = pd.merge(df4a, df3a, how = 'outer' ,on=['India_State_UT'])
df5 = pd.merge(df4a, df4b, how = 'outer' ,on=['India_State_UT'])
df6 = pd.merge(df5, df5a, how = 'outer' ,on=['India_State_UT'])
df6[:10]
#print(df1)
#df4a.fillna(0)
#def TotalPersonsArrestedbyageandSexSummery(value):
    #if value < 5000:
     #   return "Medium"
    #elif 5000 <= value < 12000:
     #   return "High"
    #else:
     #   return "Low"
# Create a new column using map()
#df6['TotalPersonsArrestedbyageandSexSummery'] = df6['TotalPersonsArrestedbyageandSex'].map(TotalPersonsArrestedbyageandSexSummery)

#print(df6)

#df6.aggregate({"RateofCognizableCrimesIPC2022":['sum', 'min'], "ChargesheetingRate2022":['max', 'min']})


