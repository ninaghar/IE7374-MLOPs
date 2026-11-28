"""TFX Transform preprocessing for the UCI Bank Marketing dataset."""
import tensorflow_transform as tft
import bank_constants

def preprocessing_fn(inputs):
    outputs = {}
    for key in bank_constants.NUMERIC_FEATURE_KEYS:
        outputs[bank_constants.transformed_name(key)] = tft.scale_to_0_1(inputs[key])
    for key in bank_constants.ZSCORE_FEATURE_KEYS:
        outputs[bank_constants.transformed_name(key)] = tft.scale_to_z_score(inputs[key])
    for key in bank_constants.BUCKET_FEATURE_KEYS:
        outputs[bank_constants.transformed_name(key)] = tft.bucketize(
            inputs[key], bank_constants.FEATURE_BUCKET_COUNT[key])
    for key in bank_constants.CATEGORICAL_FEATURE_KEYS:
        outputs[bank_constants.transformed_name(key)] = tft.compute_and_apply_vocabulary(inputs[key])
    outputs[bank_constants.transformed_name(bank_constants.LABEL_KEY)] = (
        tft.compute_and_apply_vocabulary(inputs[bank_constants.LABEL_KEY]))
    return outputs
