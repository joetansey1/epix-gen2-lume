# Lighting checks • Garmin Epix Gen 2

SDK 9.3.1, epix2 simulator, API 5.2.0. Each app ran from its signed release PRG. Only the isolated simulator process received a clock offset. No test clock is compiled into the apps.

Each boundary was approached from three seconds before it. The same running face was sampled before and after the clock rolled over. The comparison uses mean RGB levels in the center 286 × 286 region of the 416 × 416 display against the day and night reference frames. Values below are 8-bit channel averages, not physical brightness measurements.

| Project | 19:00 • day → night | 00:00 • night → night | 07:00 • night → day |
|---|---|---|---|
| Alpinist | 64.02 → 6.16 | 4.79 → 4.69 | 6.11 → 64.42 |
| Tentagraph | 68.95 → 6.06 | 5.2 → 5.19 | 6.06 → 69.0 |
| Lion | 116.18 → 11.61 | 10.76 → 10.75 | 11.61 → 116.45 |
| Moon | 36.94 → 9.64 | 8.99 → 8.96 | 9.64 → 36.94 |
| Reduced | 38.05 → 8.95 | 8.3 → 8.27 | 8.95 → 39.21 |
| Trench | 231.41 → 23.35 | 22.31 → 22.28 | 23.35 → 231.53 |
| Lawrence | 219.73 → 18.91 | 17.09 → 17.06 | 18.93 → 219.76 |
| RAF | 211.85 → 6.68 | 4.55 → 4.4 | 6.58 → 211.58 |
| Rail | 227.91 → 8.32 | 5.78 → 5.75 | 8.32 → 227.75 |
| Hejaz | 224.55 → 6.23 | 4.34 → 4.5 | 6.33 → 224.59 |

The Alpinist and both Grand Seiko date regions changed at midnight. The Alpinist manual menu was exercised in the simulator with Day at night, Night during the day, and Auto restored. Daytime dial files match the originals byte for byte. All ten app identifiers are distinct.

One earlier Tokyo Lion midnight check returned unexpectedly bright readings. A fresh session passed all three transitions on the same binary and showed the date advancing from 14 to 15. The cause of the earlier reading was not established. The table records completed passing runs.

The display gallery shows awake renders. The simulator cannot establish physical battery life or certify panel longevity.

## Always-on sample

The RAF face was run in the simulator’s Always-On display mode. Five successive simulated minute changes yielded 1092, 1086, 1096, 1100, 1094 nonblack pixels inside a radius of 204 pixels. This inset excludes the bezel. Each frame used under 1% of that area. No sampled pixel remained lit in all five frames. This check sampled the common low-power path on one design.

## Fresh-session recheck

After an interrupted run, the simulator logged startup signature warnings for GS9SC5, HJ1916 and RAF6B. In a clean session without the clock offset, the same three PRGs and SLGC009 all launched and displayed their correct dials. No signature warnings recurred. No hardware install was attempted.
