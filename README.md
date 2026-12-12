# Lesson 21: Sampling Basics

## What I did
I used a made-up population of 1,000 students (generated in Python) and picked samples of 100 in four ways. Then I compared each sample's mean score with the population mean.

| Group | Mean score | Gap from population |
|---|---|---|
| Population | 64.06 | |
| Simple random | 65.51 | +1.46 |
| Systematic (every 10th) | 64.72 | +0.66 |
| Stratified by year | 62.76 | -1.30 |
| Library users only (biased) | 68.48 | +4.43 |

I also repeated the random sampling 1,000 times in Python. About 95% of the sample means fell between 62.1 and 66.0.

## What I learned
- A population is everyone of interest. A sample is the part I measure.
- Samples differ from the population by chance, even when chosen fairly.
- Sampling only library users was biased: in this data they study more, so their scores are higher.
- One run cannot show which fair method is best. Stratified was not the closest here.
- The mean and standard deviation of a sample are descriptive statistics. Using them to estimate all 1,000 students is inference.

## Files
- `sampling.xlsx`: Summary, Population and Variable types sheets
- `sampling.py`: script that generates the data, samples and image
- `linkedin_post.png`
