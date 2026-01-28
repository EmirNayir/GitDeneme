import pandas as pd

fn = 'mackolik_canli_sonuclar_selenium.xlsx'
try:
    df = pd.read_excel(fn)
    print('Columns:')
    print(df.columns.tolist())
    print('\nShape:', df.shape)
    print('\nFirst 20 rows:')
    with pd.option_context('display.max_columns', None, 'display.width', 200):
        print(df.head(20).to_string(index=False))
except Exception as e:
    print('Error reading file:', e)
