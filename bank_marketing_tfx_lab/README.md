# Bank Marketing TFX Feature Engineering Lab

Adapted from the provided Census Income TFX feature engineering notebook.

## Dataset
UCI Bank Marketing, original `bank-full.csv` (45,211 records); downloaded inside the notebook from https://archive.ics.uci.edu/dataset/222/bank+marketing.

## Changes from original lab
- Replaced Census Income with Bank Marketing data and a new classification label (`y`).
- Excluded `duration` to avoid information unavailable before a marketing call.
- Bucketed `age` into 5 groups.
- Standardized `balance` with `tft.scale_to_z_score`.
- Scaled `campaign` and `previous` to [0,1] with `tft.scale_to_0_1`.
- Encoded nine string features and target `y` with vocabularies.
- Added customer age and target-distribution plots.

## Pipeline
ExampleGen -> StatisticsGen -> SchemaGen -> ExampleValidator -> Transform.

## Run
Use Linux Python 3.11. In a virtual environment install `tfx==1.21.0 pandas matplotlib notebook ipykernel`. Open `Bank_Marketing_TFX_Feature_Engineering.ipynb` and run all cells in order. This creates the dataset under `data/bank_marketing` and TFX artifacts under `pipeline_bank_marketing`. The notebook also writes the two Python modules, so keep them synchronized.


## Pipeline Execution and Results

The Bank Marketing dataset was processed using a TensorFlow Extended (TFX) pipeline consisting of five components: ExampleGen, StatisticsGen, SchemaGen, ExampleValidator, and Transform.

### 1. Dataset Exploration

The original Census Income dataset was replaced with the UCI Bank Marketing dataset, containing 45,211 customer records in the full version.

The dataset includes customer information such as age, job, education, account balance, and previous marketing interactions. The target variable indicates whether a customer subscribed to a term deposit.

![Dataset Overview](screenshots/dataset_overview.png)

### 2. ExampleGen — Data Ingestion

ExampleGen reads the Bank Marketing CSV file and converts the records into TensorFlow's TFRecord format. It also divides the data into training and evaluation datasets.

This step prepares the raw data for the remaining pipeline components.

![ExampleGen Output](screenshots/examplegen.png)

### 3. StatisticsGen — Data Analysis

StatisticsGen analyzes the dataset and generates descriptive statistics, including feature distributions, value ranges, and missing-value information.

These statistics help us understand the data before applying transformations.

![StatisticsGen Output](screenshots/statisticsgen.png)

### 4. SchemaGen — Schema Generation

SchemaGen automatically generates a schema based on the dataset's statistics.

The schema describes the expected features and their data types, such as numerical and categorical values.

This schema is later used by ExampleValidator to check data quality.

![SchemaGen Output](screenshots/schemagen.png)

### 5. ExampleValidator — Data Validation

ExampleValidator compares the dataset statistics against the generated schema to identify potential data quality issues, such as unexpected feature types, missing required values, or out-of-range values.

![ExampleValidator Output](screenshots/examplevalidator.png)

**Anomaly Detection Results:**

"The ExampleValidator component did not identify any anomalies under the generated schema. This indicates that the dataset passed the schema validation checks performed by the pipeline."

### 6. Transform — Feature Engineering

The Transform component prepares raw data for machine learning by converting features into numerical representations.

The following modifications were made to the original pipeline:

- **Age Bucketing:** Divided customer ages into five buckets.
- **Z-score Standardization:** Standardized customer account balances using the mean and standard deviation.
- **Min-Max Scaling:** Scaled numerical features such as campaign and previous contact counts.
- **Categorical Encoding:** Converted categorical features such as job, education, and marital status into numerical indices.

These transformations make the data suitable for use in a machine learning pipeline.

![Transform Output](screenshots/transform.png)

### Conclusion

The lab demonstrates how TFX can automate data ingestion, statistical analysis, schema generation, validation, and feature engineering.

By replacing the original dataset and introducing new feature transformations, the project extends the provided lab while retaining its original pipeline structure.