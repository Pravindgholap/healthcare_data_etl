-- Landing tables

CREATE TABLE IF NOT EXISTS landing_openfda (
    safetyreportid VARCHAR,
    receivedate VARCHAR,
    seriousness VARCHAR,
    medicinalproduct VARCHAR,
    reaction VARCHAR,
    patientsex VARCHAR,
    patientage VARCHAR
);

CREATE TABLE IF NOT EXISTS landing_clinical_trials (
    nctid VARCHAR,
    title VARCHAR,
    condition VARCHAR,
    phase VARCHAR,
    enrollment INTEGER
);

CREATE TABLE IF NOT EXISTS landing_rxnorm (
    drug_name VARCHAR,
    rxcui VARCHAR,
    synonym VARCHAR
);

---------------------------------------------------------

CREATE SEQUENCE IF NOT EXISTS drug_seq START 1;
CREATE SEQUENCE IF NOT EXISTS condition_seq START 1;

---------------------------------------------------------

CREATE TABLE IF NOT EXISTS dim_drug (

    drug_key INTEGER PRIMARY KEY,

    drug_name VARCHAR UNIQUE

);

---------------------------------------------------------

CREATE TABLE IF NOT EXISTS dim_condition (

    condition_key INTEGER PRIMARY KEY,

    condition_name VARCHAR UNIQUE

);

---------------------------------------------------------

CREATE TABLE IF NOT EXISTS fact_adverse_events (

    report_id VARCHAR PRIMARY KEY,

    drug_key INTEGER,

    condition_key INTEGER,

    seriousness VARCHAR,

    patient_age VARCHAR,

    patient_sex VARCHAR,

    received_date DATE

);