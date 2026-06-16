CREATE DATABASE electricity;

USE electricity;

CREATE TABLE cleaned_demand_data (
    Time TIME,
    NR_DMD FLOAT,
    WR_DMD FLOAT,
    SR_DMD FLOAT,
    ER_DMD FLOAT,
    NER_DMD FLOAT,
    All_India_Demand FLOAT
);