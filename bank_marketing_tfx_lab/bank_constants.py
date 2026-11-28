"""Features for UCI Bank Marketing (bank-full.csv)."""
CATEGORICAL_FEATURE_KEYS = [
    'job', 'marital', 'education', 'default', 'housing',
    'loan', 'contact', 'month', 'poutcome'
]
NUMERIC_FEATURE_KEYS = ['campaign', 'previous']
ZSCORE_FEATURE_KEYS = ['balance']
BUCKET_FEATURE_KEYS = ['age']
FEATURE_BUCKET_COUNT = {'age': 5}
LABEL_KEY = 'y'

def transformed_name(key):
    return key + '_xf'
