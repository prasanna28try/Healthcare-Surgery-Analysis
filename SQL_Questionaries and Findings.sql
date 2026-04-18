create database healthcare_analysis;
use healthcare_analysis;

select * from surgery;

-- 1. Which surgery types generate the highest total cost over the years?
select surgery_type, max(cost) from surgery group by surgery_type;

-- 2.Is there a difference in average cost between major and minor surgeries?
select surgery_category, avg(cost) from surgery where surgery_category between 'Major' and 'Minor' group by surgery_category;

-- 3.Which hospitals perform the highest number of surgeries?
select hospital, count(surgery_type) from surgery group by hospital;

-- 4.Which hospital has the highest average patient satisfaction score?
select hospital, avg(patient_satisfaction) from surgery group by hospital;

-- 5.What percentage of surgeries are covered by insurance?
select surgery_type, round(100.00 * sum(case when lower(insurance_covered) = 'Yes' then 1 else 0 end) / count(*), 2) as insurance_percent from surgery group by surgery_type;

-- 6.Do insured patients tend to have higher surgery costs compared to non-insured patients?
select insurance_covered, max(cost) from surgery group by insurance_covered;

-- 7.Which surgery types are associated with the longest average hospital stay?
select surgery_type, max(length_of_stay) from surgery group by surgery_type;

-- 8.What is the average cost per hospital?
select hospital, avg(cost) from surgery group by hospital;

-- 9.Which region has the highest average surgery cost?
select region, avg(cost) from surgery group by region;

-- 10.How has the number of surgeries changed year by year from 2022 to 2025?
select year(str_to_date(surgery_date, '%Y-%m-%d'))as 'year', count(*) as 'total_surgery' from surgery where str_to_date(surgery_date, '%Y-%m-%d') is not null group by year order by year;
