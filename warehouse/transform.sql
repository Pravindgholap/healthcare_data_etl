
DELETE FROM fact_adverse_events;
DELETE FROM dim_drug;
DELETE FROM dim_condition;

------------------------------------------------------------
-- Drug Dimension
------------------------------------------------------------

INSERT INTO dim_drug
(
    drug_key,
    drug_name
)

SELECT
    ROW_NUMBER() OVER (ORDER BY medicinalproduct) AS drug_key,
    medicinalproduct

FROM
(
    SELECT DISTINCT medicinalproduct

    FROM landing_openfda

    WHERE medicinalproduct IS NOT NULL
      AND medicinalproduct <> ''
) t;

------------------------------------------------------------
-- Condition Dimension
------------------------------------------------------------

INSERT INTO dim_condition
(
    condition_key,
    condition_name
)

SELECT
    ROW_NUMBER() OVER (ORDER BY reaction) AS condition_key,
    reaction

FROM
(
    SELECT DISTINCT reaction

    FROM landing_openfda

    WHERE reaction IS NOT NULL
      AND reaction <> ''
) t;

------------------------------------------------------------
-- Fact Table
------------------------------------------------------------

INSERT INTO fact_adverse_events
(
    report_id,
    drug_key,
    condition_key,
    seriousness,
    patient_age,
    patient_sex,
    received_date
)

SELECT

    l.safetyreportid,

    d.drug_key,

    c.condition_key,

    l.seriousness,

    l.patientage,

    l.patientsex,

    TRY_CAST(l.receivedate AS DATE)

FROM landing_openfda l

LEFT JOIN dim_drug d
ON l.medicinalproduct = d.drug_name

LEFT JOIN dim_condition c
ON l.reaction = c.condition_name;

------------------------------------------------------------
-- Validation Queries
------------------------------------------------------------

-- SELECT COUNT(*) FROM fact_adverse_events;

-- SELECT COUNT(*) FROM dim_drug;

-- SELECT COUNT(*) FROM dim_condition;

------------------------------------------------------------
-- Example Analytics
------------------------------------------------------------

-- Top Drugs
--
-- SELECT
--     d.drug_name,
--     COUNT(*) AS reports
-- FROM fact_adverse_events f
-- JOIN dim_drug d
-- ON f.drug_key = d.drug_key
-- GROUP BY d.drug_name
-- ORDER BY reports DESC;

------------------------------------------------------------

-- Serious Cases

-- SELECT
-- seriousness,
-- COUNT(*)
-- FROM fact_adverse_events
-- GROUP BY seriousness;

------------------------------------------------------------

-- Gender Distribution

-- SELECT
-- patient_sex,
-- COUNT(*)
-- FROM fact_adverse_events
-- GROUP BY patient_sex;

------------------------------------------------------------