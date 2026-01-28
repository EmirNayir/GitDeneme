import pandas as pd

df = pd.read_excel('mackolik_canli_sonuclar_parsed.xlsx')
print('Toplam Maç Sayısı:', len(df))
print('\nSütunlar:', df.columns.tolist())
print('\nİlk 25 satır:\n')
with pd.option_context('display.max_columns', None, 'display.width', 400):
    print(df.head(25).to_string(index=False))

print(f'\n\nSonuç: {len(df)} maçın lig, takımlar, skorlar ve oranları kaydedildi.')
