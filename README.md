# Nifty / Gold Switch

## What this is
I'm building a tool to test one question: when should you hold Nifty (India's top 50 companies), and when should you hold gold? I'm testing simple switching rules on real prices from 2009 onwards and comparing them with just holding Nifty, just holding gold, or holding both.

## Why I'm building it
I saw people switching between Nifty and gold and making good money, and I wanted to find out if it actually works or if it's just luck. I want to study quant finance in college, and I'm a complete beginner at coding, so I'm learning Python by building this one piece at a time. I'm using Claude (an AI) as a tutor, but the code here is written by me.

## Progress
- Day 1 (29 Dec 2026): Wrote my first Python file. It loads daily NIFTYBEES and GOLDBEES prices, calculates the Nifty/Gold ratio, and draws it with real dates.

## What I learned
- Check the data before trusting any result. In December 2019 both funds split their units, and the price data was wrong for two days, which made the ratio look 10 times too high. I spotted the spike and questioned it.
- My first bugs: a file path needs quote marks, one missing letter breaks everything, and the last red line of an error usually tells you what's wrong.
- When the ratio goes up, Nifty is beating gold. When it goes down, gold is winning.

## The chart
![Nifty/Gold ratio](ratio_chart.png)

## Next
Add a Donchian channel rule (switch when the ratio breaks out of its 20-day high or low) and test how it does against just holding Nifty.
