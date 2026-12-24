# ECO346 Lab Exam, FA24-BED-043
Name: Maryam Mohsin  
Roll No: FA24-BED-043

  
N = 43. Focus country: Comoros (k = 43). Focus district: Hafizabad (k = 43).
Changes: **W1** (earlier year) and **D1** (stricter threshold).

To reproduce: `pip install -r requirements.txt`, then `python code/lab_world.py` and `python code/lab_district.py`.

## W1: 2018 beside 2023

![2018 and 2023 solar share](figures/lab_w1_solar_2018_2023.svg)

| Across mapped units with a value | 2018 | 2023 |
|---|---|---|
| Units (ISO_A3_EH) | 171 | 169 |
| Mean solar share (%) | 1.74 | 4.77 |
| Median (%) | 0.42 | 2.22 |
| Middle half of units, 25th to 75th percentile (%) | 0.03 to 2.12 | 0.31 to 6.64 |
| 90th percentile (%) | 4.81 | 12.69 |
| Standard deviation (points) | 3.01 | 6.19 |
| Units at zero | 38 | 20 |
| Units at 5% or more | 17 | 58 |
| Units at 10% or more | 8 | 26 |
| Maximum (%) | 16.3 (Namibia) | 40.0 (Palestine) |
| Comoros (%) | 0.0 | 0.0 |

Means and medians are unweighted: each map unit counts once, so they are not world solar shares.

### Reading the maps

Both maps use Equal Earth and one color scale from 0 to 40%, so a given color means the same share in both years. The 2018 map is almost uniformly pale: half of the units were at or below 0.42%. Its highest values were in Namibia (16.3%), Palestine (14.3%), Yemen (13.8%), Eritrea (12.8%) and Vanuatu (12.5%).

The 2023 map is visibly darker. The leaders were Palestine (40.0%), Namibia (27.0%), Lebanon (22.3%), Luxembourg (20.6%) and Chile (20.1%). Small units such as Palestine, Lebanon and Luxembourg are hard to see despite their high shares.

Among the 169 units with values in both years, 134 rose, 14 fell and 21 were unchanged. The median change was 1.02 points and the mean 3.02. The mean exceeds the median because some units rose sharply: Palestine (+25.7 points), Lebanon (+21.9), Hungary (+17.5), El Salvador (+14.4) and DR Congo (+14.0). The larger standard deviation in 2023 shows that units also became more unequal in their solar shares.

### Prediction and result

I predicted similar map coverage and a similar Comoros share. Both were right: 171 units had values in 2018 and 169 in 2023, and Comoros was 0% in both. I had not considered how much the map would change: the maximum rose from 16.3% to 40%. The Chapter 7 idea is the join: values reach the map only through matched codes. Comoros has a value but no map unit. The common colour limits make the two years comparable.

## D1: fies_raw >= 5 beside >= 4

![District maps at two thresholds](figures/lab_d1_threshold.svg)

| Survey-weighted food insecurity | >= 4 | >= 5 |
|---|---|---|
| All surveyed households (%) | 12.89 | 7.34 |
| Mean of 126 district shares (%) | 14.23 | 7.95 |
| Median district (%) | 12.33 | 6.23 |
| Middle half of districts (%) | 7.26 to 20.01 | 2.47 to 10.57 |
| Standard deviation (points) | 10.05 | 7.57 |
| Range (%) | 0.7 to 58.8 | 0.0 to 49.9 |
| Districts at zero | 0 | 8 |
| Fisher-Jenks upper breaks (%) | 7.5, 14.8, 23.0, 32.0, 58.8 | 3.9, 8.7, 15.5, 28.6, 49.9 |
| Districts in classes 1 to 5 | 34, 44, 31, 12, 5 | 43, 42, 25, 14, 2 |
| Hafizabad share (%) | 6.4 | 3.3 |
| Hafizabad class | 1 | 1 |
| Hafizabad rank of 126 (1 = lowest) | 26 | 40 |

| Province (%) | >= 4 | >= 5 |
|---|---|---|
| Balochistan | 20.9 | 13.9 |
| Sindh | 13.8 | 6.6 |
| Punjab (incl. Islamabad) | 12.7 | 7.7 |
| Khyber Pakhtunkhwa | 9.0 | 5.0 |

### Reading the maps

At >= 4, the darker districts are concentrated in Balochistan and Sindh, with isolated high values elsewhere, such as Layyah in Punjab (41.0%). The highest shares are Awaran (58.8%), Barkhan (49.9%), Jaffarabad (41.1%), Layyah (41.0%) and Nasirabad (37.7%).

At >= 5, shares are lower and the highest are Barkhan (49.9%), Awaran (36.3%), Dera Bugti (28.6%), Kachhi (22.0%) and Khuzdar (22.0%). Sindh falls more than Punjab, so their order reverses. The district ranking also changes: the rank correlation between the two measures is 0.72.

The two maps have different breaks, so the same colour does not mean the same percentage. A darker colour on the right means a higher class within that map, not a rise in food insecurity. Hafizabad stays in class 1 while its rank moves from 26th to 40th lowest, because other districts fell further in percentage points or reached zero.

Grey areas were not surveyed. Hatched districts have fewer than 50 households (seven districts), so their estimates, including Awaran's, need particular caution.

### Prediction and result

I predicted Hafizabad's share would fall and its class stay the same. Both were right: it fell from 6.4% to 3.3% and stayed in class 1. I missed how far the breaks would move: 29 districts moved down a class, 23 moved up and 74 stayed. The Chapter 7 idea is classification schemes: Fisher-Jenks breaks depend on the distribution, so a class is relative, not a fixed level of food insecurity.
