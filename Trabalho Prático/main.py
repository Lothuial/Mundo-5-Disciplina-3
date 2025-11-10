import pandas as pd

pico = pd.read_csv('assets/pico.csv', sep=';', engine='python', encoding='utf-8')
pd.set_option('display.max_rows', 9999)

print(pico.info())
print(pico.head(16))
print(pico.tail(16))

clean1 = pico.copy()
clean2 = pico.copy()

clean1['Calories'] = clean1['Calories'].astype('Int64').fillna(0)
print(clean1['Calories'])

clean1['Date'] = clean1['Date'].fillna('1900/01/01')
print(clean1['Date'])

clean1['Date'] = pd.to_datetime(clean1['Date'], errors='coerce')
print(clean1['Date'])

clean1['Date'] = clean1['Date'].replace('1900-01-01', pd.NaT)
clean1['Date'] = pd.to_datetime(clean1['Date'], errors='coerce')
print(clean1['Date'])

clean1['Date'] = clean1['Date'].replace('20201226', '2020-12-26')
clean1['Date'] = pd.to_datetime(clean1['Date'], errors='coerce')
print(clean1['Date'])

clean1.dropna(subset=['Date'], inplace=True)
print(clean1)


clean2['Calories'] = clean2['Calories'].astype('Int64').fillna(0)
clean2['Date'] = pd.to_datetime(clean2['Date'], errors='coerce', format='mixed')
clean2.dropna(subset=['Date'], inplace=True)
print(clean2)
clean2.to_csv('output/cleanPico.csv', sep=';', index=False)