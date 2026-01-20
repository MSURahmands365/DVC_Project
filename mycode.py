import pandas as pd 
import os

data={'Name':['Ali','Fatima','Zaid','Tariq'],
      'Age':[20,23,50,69],
      'City':['Gujrat','Islamabad','Karachi','Lahore']
  
}
df=pd.DataFrame(data)
data_dir='data'
os.makedirs(data_dir, exist_ok=True)

file_path=os.path.join(data_dir,'Sample_data.csv')
df.to_csv(file_path,index=False)
print(f"csv is saved to {file_path}")
