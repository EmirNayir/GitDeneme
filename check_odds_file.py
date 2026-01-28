import pandas as pd

fn = 'mackolik_with_odds_from_html.xlsx'
try:
    df = pd.read_excel(fn)
    print('Columns:')
    print(df.columns.tolist())
    print('\nFirst 15 rows:')
    with pd.option_context('display.max_columns', None, 'display.width', 300):
        print(df.head(15).to_string(index=False))
except Exception as e:
    print('Error:', e)
