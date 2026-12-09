# Week 1.6, Session 1: Task 5

from datetime import datetime

from feed import QuakeFeed
from quake import Quake


class QuakeDatasetError(Exception):
    """
    An exception type for errors involving QuakeDataset.
    """


class QuakeDataset:
    """
    An earthquake dataset obtained from a USGS data feed.
    """

    def __init__(self, feed):
        """
        Creates an empty dataset, linked to a specific data feed.
        """
        if not isinstance(feed, QuakeFeed):
            raise TypeError("feed must be specified as a QuakeFeed object")

        self.feed = feed
        self.data = []

    def read_feed(self):
        """
        Refreshes this dataset with data from the linked feed.

        The new data replaces any existing data.
        """
        reader = self.feed.reader()
        for info in reader:
            time = info["time"]
            time = datetime.fromisoformat(time)
            longitude = info["longitude"]
            latitude = info["latitude"]
            depth = info["depth"]
            mangitude = info["mag"]
            q = Quake(time, longitude, latitude, depth, mangitude)
            self.data.append(q)

        # when: datetime
        # longitude: float
        # latitude: float
        # depth: float
        # magnitude: float

        # Write code here to replace existing data with new earthquake data.
        # Use the value returned by the feed's reader() method as the
        # subject of a for loop.

        # Keep in mind that the items obtained by this for loop will be
        # dictionaries. You will need to extract the required values from
        # each dictionary and convert them into the required types before
        # creating a Quake object and storing it in the list.

    def __len__(self):
        """
        Returns the size of this dataset.
        """
        return len(self.data)

    def __str__(self):
        """
        Returns information on this dataset as a string.
        """
        stringdata = []
        stringdata.append(f"{len(self)} quakes, from {self.feed}")
        stringdata.append(f"Mean depth = {self.mean_depth()}")
        stringdata.append(f"Mean Magnitude = {self.mean_magnitude()}")
        stringdata.append("\n")
        strongest = self.strongest_quake()
        stringdata.append(f"Strongest quake occured at {strongest.when}")
        stringdata.append(f"at {strongest.longitude} longitude, {strongest.latitude} latitude")
        stringdata.append(f"the depth was {strongest.depth}")
        stringdata.append(f"the magnitude was {strongest.magnitude}")

        stringoutput = ""
        for i in stringdata:
            stringoutput += i + "\n"
        return stringoutput
        # Write code here to create and return a string representation
        # (Include number of quakes and details of the feed that was used)

    def mean_depth(self):
        """
        Returns the mean depth of the quakes in this dataset.
        """
        if len(self.data) == 0:
            raise QuakeDatasetError("dataset is empty")

        total = sum(float(quake.depth) for quake in self.data)
        return total / len(self.data)

    def mean_magnitude(self):
        """
        Returns the mean magnitude of the quakes in this dataset.
        """
        if len(self.data) == 0:
            raise QuakeDatasetError("dataset is empty")

        total = sum(float(quake.magnitude) for quake in self.data)
        return total / len(self.data)
        # Write code here that computes the mean magnitude of all the
        # quakes currently in the dataset

    def shallowest_quake(self):
        """
        Returns details of the shallowest quake in this dataset.
        """
        if len(self.data) == 0:
            raise QuakeDatasetError("dataset is empty")

        shallowest = self.data[0]
        for quake in self.data[1:]:
            if quake.depth < shallowest.depth:
                shallowest = quake
        return shallowest

    def strongest_quake(self):
        """
        Returns details of the strongest quake in this dataset.
        """
        if len(self.data) == 0:
            raise QuakeDatasetError("dataset is empty")

        deepest = self.data[0]
        for quake in self.data[1:]:
            if quake.depth > deepest.depth:
                deepest = quake
            return deepest
        # Write code here that finds and returns the strongest quake
        # (i.e., the one with the largest magnitude)
