from typing import TYPE_CHECKING
from influx import Influx
from influxdb_client import Point, Dialect
from datetime import datetime

miles = []

class GlobalVar():
    miles = 0
    car_num = 0
    results = ["Enter more recent data","Enter more recent data","Enter more recent data"]
    # list of vehicles I want to track
    vehicles =  "car"
    flag = False
    miles = [1]

# /* Name: write_to_db
#  * Parameter: int
#  * Return: nothing
#  * Description: Writes to selected bucket in influxdb. By knowing which car is selected (TRUE),
#  * will write to that vheicle and mileage entered in the field. We then set the car number
#  * to grab mileage for said car adn write to our list
#  */

class Write_to_db():

    def write_influx(self, car, service, miles, date):
        print(car)
        print(service)
        print(miles)
        point = ((Point(car).field(service, int(miles)).time(date + 'T12:00:00Z'))) # Create point to write to DB
        Influx.write_api.write(bucket=Influx.bucket, org=Influx.org, record=point) # Call API to write from influx class
            #GlobalVar.car_num = 1
        # self.build_query(car)

# /* Name: build_query
#  * Parameter: none
#  * Return: list
#  * Description: Function queries influxdb bucket for mileage. Range goes back 1 month for now.
#  */

    def build_query(self, type_query, flag, vehicle, days):

        result = []
        results = []

        if flag == 1:
            # Build flux query to grab a specific field for all cars
            query = f'from(bucket: "{Influx.bucket}")\
            |> range(start:-{days}d)\
            |> filter(fn: (r) => r._measurement == "Honda Civic" or r._measurement == "Subaru Outback" or r._measurement == "Toyota T100" or r._measurement == "Toyota Tundra")\
            |> filter(fn:(r) => r._field == "{type_query}")'
            result = Influx.query_api.query(org=Influx.org, query=query)

            for table in result:
                for record in table.records:
                    date = record.get_time()
                    newdate = datetime.date(date)

                    if type_query == "Mileage":
                        results.append((record.get_measurement(),record.get_value(),str(newdate)))
                    else:
                        results.append((record.get_measurement(),record.get_field(),record.get_value(),str(newdate)))
            return results

        # Flux query to grab specific field and vehicle.
        elif flag == 2:
            query = f'from(bucket: "{Influx.bucket}")\
            |> range(start:-{days}d)\
            |> filter(fn: (r) => r._measurement == "{vehicle}")\
            |> filter(fn:(r) => r._field == "{type_query}")'
            result = Influx.query_api.query(org=Influx.org, query=query)

            for table in result:
                for record in table.records:
                    date = record.get_time()
                    newdate = datetime.date(date)

                    if type_query == "Mileage":
                       results.append((record.get_measurement(),record.get_value(),str(newdate)))
                    else:
                        results.append((record.get_measurement(),record.get_field(),record.get_value(),str(newdate)))
            return results

        # Flux qyery to grab all service for all vehicles
        elif flag == 3:
            query = f'from(bucket: "{Influx.bucket}")\
            |> range(start:-{days}d)\
            |> filter(fn: (r) => r._measurement =~ /^{vehicle}.*/)\
            |> filter(fn:(r) => r._field != "Mileage")'
            result = Influx.query_api.query(org=Influx.org, query=query)

            for table in result:
                for record in table.records:
                    date = record.get_time()
                    newdate = datetime.date(date)

                    results.append((record.get_measurement(),record.get_field(),record.get_value(),str(newdate)))
            return results
        # elif flag == 4:
        #     query = f'from(bucket: "{Influx.bucket}")\
        #     |> range(start:-{days}d)\
        #     |> filter(fn: (r) => r._measurement =~ /^{vehicle}.*/)\
        #     |> filter(fn:(r) => r._field != "Mileage")'
        #     result = Influx.query_api.query(org=Influx.org, query=query)

        #     results = []
        #     for table in result:
        #         for record in table.records:
        #             date = record.get_time()
        #             newdate = datetime.date(date)

        #             results.append((record.get_measurement(),record.get_field(),record.get_value(),str(newdate)))
        #     return results
        else:
            print("WHAT AM I DOING HERE????")
            # query = f'from(bucket: "{Influx.bucket}")\
            # |> range(start:-{days}d)'
            # result = Influx.query_api.query(org=Influx.org, query=query)

            # results = []
            # for table in result:
            #     for record in table.records:
            #         results.append(record.get_measurement())
            # vehicles = set(results)
            # return vehicles
