# This script prepares the features for the model training. It reads the cleaned data, selects the relevant features, and saves them to a new file.
import pandas as pd

from extract_features import extract_feature

dt = pd.read_csv('./clean_data.csv')
# {label: 1, URL: 'https://github.com'}

features = []
# {}

for row in dt.itertuples():
    url = row.URL
    label = row.label

    feature_dict = extract_feature(url)
    # {URLLength: 20, HostnameLength: 10, PathLength: 5, QueryLength: 0, HostnameLetters: 8, URLLetters: 15, HostnameDigits: 2, URLDigits: 3, HostnameSpecials: 0, URLSpecials: 1, SubdomainLength: 0, DomainLength: 6, SuffixLength: 3}

    feature_dict['label'] = label
    # {label: 1, URLLength: 20, HostnameLength: 10, PathLength: 5, QueryLength: 0, HostnameLetters: 8, URLLetters: 15, HostnameDigits: 2, URLDigits: 3, HostnameSpecials: 0, URLSpecials: 1, SubdomainLength: 0, DomainLength: 6, SuffixLength: 3}

    features.append(feature_dict)
    # [
    #     {label: 1, URLLength: 20, HostnameLength: 10, PathLength: 5, QueryLength: 0, HostnameLetters: 8, URLLetters: 15, HostnameDigits: 2, URLDigits: 3, HostnameSpecials: 0, URLSpecials: 1, SubdomainLength: 0, DomainLength: 6, SuffixLength: 3},
    #     {label: 1, URLLength: 20, HostnameLength: 10, PathLength: 5, QueryLength: 0, HostnameLetters: 8, URLLetters: 15, HostnameDigits: 2, URLDigits: 3, HostnameSpecials: 0, URLSpecials: 1, SubdomainLength: 0, DomainLength: 6, SuffixLength: 3}
    # ]

pd.DataFrame(features).to_csv('./features.csv', index=False)