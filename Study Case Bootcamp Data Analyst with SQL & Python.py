import pandas as pd

# load dataset
dataset = 'https://storage.googleapis.com/dqlab-dataset/SuperStore.csv'
df = pd.read_csv(dataset);

# Pisahkan Customer Name menjadi dua komponen yaitu First_Name dan Last_Name
name = df['Customer_Name'].str.split(' ', n=1, expand=True)
df['First_Name'] = name[0]
df['Last_Name'] = name[1]

# tampilkan 5 baris pertama
print(df.head())