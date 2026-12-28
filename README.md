# WaitLab · Six buses an hour, 64% longer wait

Two services average one departure every ten minutes. Which one would you take?

![Six equal ten-minute gaps versus three pairs of two and eighteen minute gaps](waitlab.png)

## Try it in 30 seconds

Download [WaitLab.html](WaitLab.html) and open it offline. Arrive at minute 3. Switch from **Bunched** to **Even**. Your wait drops from 17 minutes to 7. Now try minute 1. The bunched service wins for that passenger.

## The decision

For a simulated route, track the share of passengers waiting over ten minutes alongside departure frequency. With equal spacing that share is zero. With alternating 2 and 18 minute gaps it reaches 40%. If frequency is fixed, investigate where buses bunch before recommending more vehicles.

The expected wait rises from 5 to 8.2 minutes. That adds 53.3 passenger-hours per 1,000 arrivals. This example does not establish what real passengers experienced or whether schedule changes are feasible.

## Why the average changes

A passenger arriving at a uniformly random time lands in a gap of length g with probability g/60. Within it the average wait is g/2. Summing g²/120 gives the expected wait in minutes. Three 18-minute gaps cover 54 minutes, so 90% of passengers arrive during them. The chance of a wait over ten minutes is the sum of max(g − 10, 0)/60.

## Reproduce

- Run `python audit.py` with Python 3.10+ to regenerate results.csv. It compares the formulas with 39,600 midpoint arrivals over 11 synthetic schedules, including one irregular case.
- Run `node test.cjs` with Node 18+ for 600 minute-by-minute checks and preset tests against the embedded JavaScript. These logic checks use a simulated document.
- Run `python chart.py` with Pillow and matplotlib installed to rebuild the comparison graphic for the two fixed examples.

Data is generated locally. Each schedule repeats hourly with no capacity limits, missed stops or passenger adaptation. Passengers arriving exactly at departure can board. No real operator data is used.

Adnan Alam · AI-assisted analytics portfolio · Day 14
