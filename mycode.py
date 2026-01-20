import pandas as pd 
import os

data={'Name':['Ali','Fatima','Zaid','Tariq'],
      'Age':[20,23,50,69],
      'City':['Gujrat','Islamabad','Karachi','Lahore']
  
}
# 2nd Version
# df=pd.DataFrame(data)
# new_row_loc={"Name":"v2","Age":18,"City":"Rawalpindi"}
# df.loc[len(df.index)]=new_row_loc

# 3rd Version 
df=pd.DataFrame(data)
new_row_loc={"Name":"V3","Age":28,"City":"Rawalakot"}
df.loc[len(df.index)]=new_row_loc
data_dir='data'
os.makedirs(data_dir, exist_ok=True)

file_path=os.path.join(data_dir,'Sample_data.csv')
df.to_csv(file_path,index=False)
print(f"csv is saved to {file_path}")
