USE electricity;

-- View dataset
SELECT * FROM cleaned_demand_data;

-- First 10 rows
SELECT * 
FROM cleaned_demand_data
LIMIT 10;

-- Average demand
SELECT AVG(All_India_Demand)
FROM cleaned_demand_data;

-- Maximum demand
SELECT MAX(All_India_Demand)
FROM cleaned_demand_data;

-- Minimum demand
SELECT MIN(All_India_Demand)
FROM cleaned_demand_data;

-- Peak demand rows
SELECT Time, All_India_Demand
FROM cleaned_demand_data
ORDER BY All_India_Demand DESC
LIMIT 5;