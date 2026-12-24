# ECO346-LAB-FA24-BED-043
Data Visualization and Techniques - Final Lab Exam
Name: Maryam Mohsin
Roll No: FA24-BED-043  

  
N = 43. Focus country: Comoros (k = 43). Focus district: Hafizabad (k = 43).
Changes: **W1** (earlier year) and **D1** (stricter threshold).

To reproduce: `pip install -r requirements.txt`, then `python code/lab_world.py` and `python code/lab_district.py`.

## W1: 2018 beside 2023

![2018 and 2023 solar share](figures/lab_w1_solar_2018_2023.svg)

| | 2018 | 2023 |
|---|---|---|
| Map units with a value (ISO_A3_EH) | 171 | 169 |
| Comoros solar share | 0.0% | 0.0% |

  
I predicted similar map coverage and a similar Comoros share. Both were right: 171 units had values in 2018 and 169 in 2023, and Comoros was 0% in both. But I had not considered how much the map would change. The maximum rose from 16.3% to 40%. The Chapter 7 idea is the join: values reach the map only through matched codes. Comoros has a value but no map unit. The common color limits make the two years comparable.  

## D1: fies_raw >= 5 beside >= 4

![District maps at two thresholds](figures/lab_d1_threshold.svg)

| | fies_raw >= 4 | fies_raw >= 5 |
|---|---|---|
| Fisher-Jenks upper breaks (%) | 7.5, 14.8, 23.0, 32.0, 58.8 | 3.9, 8.7, 15.5, 28.6, 49.9 |
| Hafizabad share | 6.4% | 3.3% |
| Hafizabad class (1-5) | 1 | 1 |

I predicted Hafizabad's share would fall and its class stay the same. it went down from 6.4% to 3.3% and stayed in class 1. But I failed to consider how far the breaks would move: 29 districts moved down a class, 23 moved up and 74 stayed. The Chapter 7 idea is classification schemes. Fisher jenks breaks depend on the distribution, so a class is relative, not a fixed level of food insecurity.
