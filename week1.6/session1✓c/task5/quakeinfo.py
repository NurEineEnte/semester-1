# Week 1.6, Session 1: Task 5

# Write a program here that uses the QuakeFeed and QuakeDataset
# classes to download earthquake data from a USGS data feed,
# analyze it and display the results

# See README.md for full details of what is required and what
# program output should look like
from dataset import QuakeDataset
from quake import  Quake
from feed import QuakeFeed
siglevel = input("please input a significance level")
timeperiod = input("please input a time period")
feed = QuakeFeed(siglevel, timeperiod)
dataset = QuakeDataset(feed)
dataset.read_feed()

print(dataset)
"""    when: datetime
    longitude: float
    latitude: float
    depth: float
    magnitude: float
"""
