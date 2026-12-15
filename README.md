# Almaty International Airport: freezing fog closes the runway for the A320neo

DA Project 2, Task 2 (ECO 423) · Sherzad Shamshitdinov, 230204053

**In one minute.** When freezing fog at Almaty airport drops below 150 m of visibility, Airbus A320neo aircraft are not allowed to take off. I checked five winters of real airport weather reports. This weather comes on 20 to 28 days every winter, mostly between 18:00 and 10:00, and it lasts about 5 hours when it starts in the evening. The afternoon is almost always clear. My advice is to plan A320neo departures around the clear window and to swap aircraft at once when the fog starts before midnight. The one-page version is in [memo.pdf](memo.pdf).

The bottleneck is my own. The brief lists passenger queues, baggage and parking for this airport. It does not list the runway in fog.

The data is real, not simulated: 92,568 official weather reports of the airport, July 2021 to June 2026.

## The case in six lines

| | |
|---|---|
| **Problem** | In January 2026 flights from Almaty left late three times because of freezing fog. On 4 January more than 20 departures were delayed. |
| **Bottleneck** | The take-off step on the runway. In freezing fog below 150 m the A320neo family may not depart, so planes stay on the stands and the delay spreads. |
| **H1** | This weather is not random. It comes at night and in the morning, a cold, humid and calm evening warns about it, and it lasts longer when it starts in the evening. |
| **H0** | No difference between parts of the day, between warning evenings and other evenings, or between evening and after-midnight episodes. |
| **Result** | All three H0 rejected at alpha = 0.05. The numbers are in the table below. |
| **Advice** | Use the clear afternoon window for A320neo departures. If the fog starts before midnight, swap the aircraft instead of waiting. Buy a real fog forecast, because the simple evening rule misses most fog nights. |

## 1. Evidence that the problem is real

| Date | Source | What it says |
|---|---|---|
| 4 Jan 2026 | [Informburo](https://informburo.kz/novosti/bolee-20-reisov-na-vylet-zaderzivaiut-v-aeroportu-almaty) | More than 20 departures are delayed at Almaty airport. Air Astana: A320 family flights are held because of freezing fog at night and visibility under 150 m. |
| 4 Jan 2026 | [NUR.KZ](https://www.nur.kz/society/2327888-kazahstancev-predupredili-o-zaderzhke-reysov/) | Same night. To restore the schedule the airline uses a reserve aircraft of FlyArystan. |
| 13 Jan 2026 | [Azattyq Rýhy](https://rus.azattyq-ruhy.kz/news/101137-reisy-air-astana-iz-almaty-zaderzhivaiutsia-iz-za-tumana-i-ogranichenii-airbus) | Evening Air Astana flights on Airbus NEO aircraft are delayed: freezing fog, visibility under 150 m, a departure limit set by the manufacturer. |
| 28 Jan 2026 | [BES.media](https://bes.media/news/reysi-air-astana-iz-almati-zaderzhivayutsya-iz-za-pogodi/) | Air Astana A320neo flights from Almaty are delayed again (Shymkent, Atyrau). Fog is forecast for three more days. |
| 14 Dec 2018 | [Informburo](https://informburo.kz/stati/zaderzhka-i-otmena-reysov-v-aeroportu-almaty-iz-za-tumana-kakie-ekipazhi-mogut-letat-v-nepogodu.html) | The airport has ICAO category IIIB since November 2018: landing down to 75 m of visibility, take-off down to 125 m. Air Astana said 99% of its pilots had IIIB approval. Flights were still delayed in fog. |

So the runway equipment and the crews are not the narrow point. The aircraft limit is.

**What I want to find.** In November to February of 2021–2026, on how many days and hours does the airport have freezing fog below 150 m? At what time of day? Does the evening weather warn about it? Does it last longer when it starts in the evening than when it starts after midnight?

## 2. Where it gets stuck

```mermaid
flowchart LR
    A[Aircraft lands] --> B[Stand: unload, clean, fuel, board]
    B --> C[De-icing]
    C --> D{{"TAKE-OFF on the runway. Freezing fog below 150 m: A320neo may not depart"}}
    D --> E[Flight to the next airport]
    D -. plane stays on the stand .-> B
    B -. no free stand .-> F[Arriving flights wait or divert]
```

Everything before the runway can work at full speed, but nothing leaves. The plane keeps its stand, the next arrival has nowhere to park, and the aircraft is missing at the next airport too.

## 3. Possible reasons why take-off stops in fog

The four reasons do not overlap: aircraft, runway, crew, ground services.

1. **Aircraft limit.** The A320neo family may not depart in freezing fog below 150 m. The airline itself names this cause in 2026, so I test it first.
2. Runway equipment. Ruled out by public facts: category IIIB allows take-off down to 125 m.
3. Crew approval. It was the cause for some airlines in 2018. Air Astana reported 99% of pilots with IIIB approval.
4. Ground services in fog (slow taxiing, de-icing queue). They slow the flow down but do not stop it.

## 4. Data

| | |
|---|---|
| Source | Iowa Environmental Mesonet, Iowa State University: archive of airport weather reports (METAR). Station [UAAA, Almaty](https://mesonet.agron.iastate.edu/sites/site.php?station=UAAA&network=KZ__ASOS). The exact request URL is in `download_data.py`. |
| Downloaded | 15 December 2026 |
| Period | 1 July 2021 to 30 June 2026 (five full winters) |
| Raw file | `data_raw.csv`: 92,568 rows, 30 columns, as the archive returned it |
| Clean file | `data_clean.csv`: 86,539 rows, 21 columns, one row per half-hour report |
| Target column | `stop_condition`: 1 if the report has freezing fog and visibility below 150 m |

A METAR is the official weather report that an airport issues every 30 minutes for pilots. The raw file is messy: US units, ten empty columns, the letter `M` for missing values, extra reports between the regular ones, typing errors in the text. `analysis.ipynb` cleans it in 10 steps and prints the row count after each step. `data_note.pdf` has the data dictionary and the bias check.

## 5. Tests

I wrote the three pairs before running the tests. Alpha = 0.05.

| # | H0 (tested) | Compared groups | Test | Result |
|---|---|---|---|---|
| 1 | The share of 6-hour blocks with a stop condition is the same in all four parts of the day. | night 10.1%, morning 10.4%, afternoon 0.8%, evening 6.0% (2,387 blocks) | chi-square | **H0 rejected**, p < 0.001 |
| 2 | The share of nights with a stop condition is the same after warning evenings and after other evenings. | 34.9% after a warning evening, 15.7% after other evenings (573 evenings) | chi-square | **H0 rejected**, p = 0.003 |
| 3 | Stop episodes that start in the evening and after midnight have the same mean length. | 4.9 hours (37 episodes) and 3.0 hours (47 episodes) | Welch t-test | **H0 rejected**, p = 0.010 |

A warning evening means that at 18:00 it is 0 °C or colder, the gap between temperature and dew point is 1 °C or less, and the wind is 2 m/s or less.

Test 2 needs an honest note. The difference is real, but the rule is weak: it catches only 15 of the 98 nights with a stop condition. It cannot be the airport's only warning.

Other numbers from the data (description, not tests):

- The stop condition lasted 400 hours in five years. 95% of these hours are in November to February.
- By winter: 23, 27, 22, 28 and 20 days with a stop condition (68, 91, 63, 98 and 60 hours). Winter 2025/26, the one in the news, was the mildest of the five.
- Two thirds of the stop hours (66.5%) fall between 18:00 and 06:00.
- There were 137 stop episodes. Half of them last 2 hours or less, 39% last 3 hours or more, and the longest lasted 13 hours.
- The dates from the news (3–4, 13 and 28 January 2026) show the stop condition in the data at the same hours.

![Freezing fog below 150 m by hour of day](fig_stop_by_hour.png)

![Hours with freezing fog below 150 m by month](fig_stop_by_month.png)

## 6. Advice: the five steps from The Goal

1. **Identify.** The take-off step in freezing fog below 150 m, from November to February, between 18:00 and 10:00.
2. **Exploit (no money).** The afternoon is almost never blocked (0.8% of blocks). On fog days give the first clear slots to the held A320neo flights, and have de-icing and the tow trucks ready for the moment visibility passes 150 m.
3. **Subordinate.** One rule for the airport and the airlines: if the stop condition starts before midnight, do not wait for it to lift, because it lasts about 5 hours on average. Swap to an aircraft without the limit, as Air Astana did with the FlyArystan reserve plane in January 2026. Do not board a flight that cannot leave.
4. **Elevate (money).** Buy or build a real fog forecast for the airport, because the simple 18:00 rule misses most fog nights. Agree with the airlines to keep reserve aircraft without the limit in Almaty from November to February.
5. **Repeat.** Next winter run the rule as an A/B test on half of the fog nights. H0: the mean departure delay is the same with and without the rule. Then look at the next slow step, which is probably de-icing after the fog lifts.

## 7. Limits

- The data shows when the limit applies. It does not show how many flights were late or for how long. I did not find a public flight-by-flight log for Almaty.
- The 150 m limit comes from airline statements in January 2026. For earlier winters the numbers show how often today's limit would have applied.
- I use the visibility from the weather report. The airline may apply the limit to the runway visual range, which is often higher at night with the runway lights on. In that case my hours are too high.
- Half-hour reports that follow each other are not independent, so the tests use 6-hour blocks, nights and episodes as rows. Fog can still last several days, so the p-values are somewhat too small.
- 1.3% of the half-hour reports are missing in the archive.

## How to run

```
pip install pandas numpy scipy matplotlib jupyter
python download_data.py        # optional: downloads data_raw.csv again
jupyter notebook analysis.ipynb   # Run All: writes data_clean.csv, results.json and the two charts
```

## Files

| File | What it is |
|---|---|
| `memo.pdf` | one page: problem, bottleneck, H1, H0, result, advice |
| `data_note.pdf` | one page: sources, data dictionary, raw to clean, bias check, what the data must not be used for |
| `data_raw.csv` | the data as downloaded |
| `data_clean.csv` | the clean data |
| `analysis.ipynb` | cleaning and the three tests, with outputs |
| `download_data.py` | downloads the raw file from the archive |
| `results.json` | every number used in the memo, written by the notebook |
| `fig_stop_by_hour.png`, `fig_stop_by_month.png` | charts made by the notebook |
