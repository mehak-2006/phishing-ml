import pandas as pd

dt = pd.read_csv('./dataset.csv')

columns_to_drop = [
    col for col in dt.columns if col != 'label' and col != 'URL'
]

dt = dt.drop(columns_to_drop, axis=1)

dt.to_csv('./clean_data.csv', index=False)