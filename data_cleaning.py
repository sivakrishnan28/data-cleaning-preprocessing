import pandas as pd
df=pd.read_csv('dataset_raw.csv')
df=df.drop_duplicates()
df['Age']=df['Age'].fillna(df['Age'].median()).astype(int)
df['Name']=df['Name'].fillna('Unknown')
df['Gender']=df['Gender'].str.capitalize()
df['Country']=df['Country'].str.upper()
df['Join Date']=pd.to_datetime(df['Join Date'],dayfirst=True,errors='coerce').dt.strftime('%d-%m-%Y')
df.columns=[c.lower().replace(' ','_') for c in df.columns]
df.to_csv('dataset_cleaned.csv',index=False)
print('Done')
