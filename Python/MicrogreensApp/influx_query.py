from typing import TYPE_CHECKING
from influx import Influx
from influxdb_client import Point, Dialect
from datetime import datetime

class Write_to_db():

    # Method to write data into InfluxDB.
    def write_influx(self, measurement, cultivar, parameter, value, date, uuid):
        # Create a data point to be written to InfluxDB
        point = ((Point(measurement)  # Create the point with the specified measurement
                  .tag("Cultivar", cultivar)  # Add a tag for the cultivar
                  .tag("Parameter", parameter)  # Add a tag for the parameter
                  .tag("UUID", uuid)  # Add a tag for the UUID
                  .field(parameter.lower().replace(" ", "_"), value)  # Add a field with the parameter as a key and value as the field's value
                  .time(date + 'T12:00:00Z')))  # Set the timestamp for the data point (with fixed time)

        # Call the InfluxDB API to write the point to the specified bucket and organization
        Influx.write_api.write(bucket=Influx.bucket, org=Influx.org, record=point)  # Write data point to InfluxDB using the write API
