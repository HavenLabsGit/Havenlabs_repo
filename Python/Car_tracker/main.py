import os
from datetime import date
from kivy.app import StringProperty
from settingsjson import settings_json
from kivy.config import Config
from car_query import Write_to_db
from app_data import *
# 0 being off 1 being on as in true / false
# you can use 0 or 1 && True or False
Config.set('graphics', 'resizable', '1')
Config.set('graphics','fullscreen','0')

# Import kivy requirements and KivyMD
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.metrics import dp
from kivy.core.text import LabelBase
from kivy.properties import ObjectProperty
from kivy.uix.settings import ScrollView, SettingOptions
from kivy.storage.jsonstore import JsonStore
from kivy.uix.anchorlayout import AnchorLayout

from kivymd.uix.label import MDLabel
from kivymd.uix.snackbar import MDSnackbar
from kivymd.app import MDApp
from kivymd.uix.menu import MDDropdownMenu
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.responsivelayout import MDResponsiveLayout
from kivymd.uix.list import IRightBodyTouch, IconRightWidget, MDList, TwoLineAvatarIconListItem, ThreeLineAvatarIconListItem, IRightBodyTouch
from kivymd.uix.button import MDIconButton, MDFillRoundFlatIconButton, MDRaisedButton
from kivymd.uix.pickers import MDDatePicker
from kivymd.uix.datatables import MDDataTable

#==========================================================================#
#****************************** Variables *********************************#
#==========================================================================#
# variables that I want to initalize when program starts
screen_manager = ObjectProperty()

#==========================================================================#
#*********************** Class Global Variables ***************************#
#==========================================================================#
class GlobalVar():
    miles = 0
    car_num = 0
    # results = ["Enter more recent data","Enter more recent data","Enter more recent data"]
    # flag = False
    # Hold date of service, set to today
    service_date = date.today()


#==========================================================================#
#******************************* Classes **********************************#
#==========================================================================#

#==========================================================================#
# Class HomeScreen is a subclass of Screen
# __init__: Initalize the SQL connections
# on_enter: Set the label to todays date
# service_list: load service to label
# car_lsit: load cars to label
#==========================================================================#

class HomeScreen(Screen):

    def __init__(self, **kw):
        super().__init__(**kw)

    def service_list(self):

        menu_items = [
            {
                "text":f"{i}",
                "viewclass": "OneLineListItem",
                "on_release": lambda x=f"{i}": self.set_service(x),
            } for i in maintenance.keys()
        ]
        self.menu = MDDropdownMenu(
            caller=self.ids.get_service,
            items=menu_items,
            width_mult=4,
            border_margin=dp(24)
        )

        self.menu.open()


    def car_list(self):


        menu_items = [
            {
                "text":f"{i}",
                "viewclass": "OneLineListItem",
                "on_release": lambda x=f"{i}": self.set_vehicle(x),
            } for i in cars
        ]
        self.menu = MDDropdownMenu(
            caller=self.ids.get_vehicle,
            items=menu_items,
            width_mult=4,
            border_margin=dp(24)
        )

        self.menu.open()


    def set_service(self, text_item):
        self.ids.get_service.text = text_item
        self.menu.dismiss()

    def set_vehicle(self, text_vehicle):
        self.ids.get_vehicle.text = text_vehicle
        self.menu.dismiss()

    def open_snackbar(self):
        MDSnackbar(
            MDLabel(
                text="Saving Mileage",
            ),
            y=dp(24),
            pos_hint={"center_x": 0.5},
            size_hint_x=0.5,
        ).open()

        #CALENDAR SECTION

    def on_save(self, instance, value, date_range):
            '''
            Events called when the "OK" dialog box button is clicked.

            :type instance: <kivymd.uix.picker.MDDatePicker object>;
            :param value: selected date;
            :type value: <class 'datetime.date'>;
            :param date_range: list of 'datetime.date' objects in the selected range;
            :type date_range: <class 'list'>;
            '''
            GlobalVar.service_date = value
            print(value)
            self.ids.date_label.text = str(value)

    def on_cancel(self, instance, value):
        '''Events called when the "CANCEL" dialog box button is clicked.'''

    def show_date_picker(self):
        date_dialog = MDDatePicker()
        date_dialog.bind(on_save=self.on_save, on_cancel=self.on_cancel)
        date_dialog.open()


    def send_information(self):

        my_db = Write_to_db()

        if (self.ids.get_vehicle.text != "Select Vehicle" and
            self.ids.mileage.text != "" and self.ids.date_label.text != ""):

            if self.ids.get_service.text == "Select Service":

                service = "Mileage"
                vehicle = self.ids.get_vehicle.text
                miles = self.ids.mileage.text
                date= self.ids.date_label.text

                my_db.write_influx(vehicle, service, miles, date)
                self.ids.mileage.error = False
                self.open_snackbar()

            else:

                service = self.ids.get_service.text
                vehicle = self.ids.get_vehicle.text
                miles = self.ids.mileage.text
                date= self.ids.date_label.text

                my_db.write_influx(vehicle, service, miles, date)
                self.ids.mileage.error = False
                self.open_snackbar()


        elif self.ids.date_label.text != "":
            self.ids.date_label.text = "Enter a Date"

        else:
            self.ids.mileage.error = True


class ViewMileage(Screen):

    def __init__(self, **kw):
        super().__init__(**kw)

        self.rows = cars
        self.my_db = Write_to_db()
        self.myMileage= self.my_db.build_query("Mileage", 1, "", 30)
        # self.myVehicles = self.my_db.build_query("", 0, "")
        self.myFilter = []

    def on_enter(self):

        self.__init__()
        print(self.myMileage)
        self.setup_table(self.myMileage)

    def setup_table(self, data):
        data_tables = MDDataTable(
            size_hint=(1, 0.6),
            use_pagination=True,
            column_data=[
                # ("", dp(1)),
                ("Vehicle", dp(30), self.sort_on_col_2),
                ("Mileage", dp(30)),
                ("Date", dp(50), self.sort_on_col_3),
            ],
            row_data=[
                # The number of elements must match the length
                # of the `column_data` list.
                (f"{i[0]}",f"{i[1]}",f"{i[2]}") for i in data ],
        )
        self.ids.box2.add_widget(data_tables)

    def sort_on_col_3(self, data):
        return zip(
            *sorted(
                enumerate(data),
                key=lambda l: l[1][2]
            )
        )

    def sort_on_col_2(self, data):
        return zip(
            *sorted(
                enumerate(data),
                key=lambda l: l[1][-1]
            )
        )

    def on_leave(self):
        # for count in self.vehicle_list:
        self.ids.box1.remove_widget(self.ids.box1.children[0])
        self.ids.box2.remove_widget(self.ids.box2.children[0])

    def set_vehicle(self, text_vehicle):
        self.ids.get_vehicle.text = text_vehicle
        if text_vehicle == "Select Vehicle":
            self.myFilter= self.my_db.build_query("Mileage", 1, "", 30)
        else:
            self.myFilter = self.my_db.build_query("Mileage", 2, text_vehicle, 30)
        self.ids.box2.remove_widget(self.ids.box2.children[0])
        self.setup_table(self.myFilter)
        self.menu.dismiss()

    def car_list(self):
        menu_items = [
            {
                "text":f"{i}",
                "viewclass": "OneLineListItem",
                "on_release": lambda x=f"{i}": self.set_vehicle(x),
            } for i in cars
        ]
        self.menu = MDDropdownMenu(
            caller=self.ids.get_vehicle,
            items=menu_items,
            width_mult=4,
            border_margin=dp(24)
        )

        self.menu.open()


class ViewService(Screen):

    def __init__(self, **kw):
        super().__init__(**kw)

        self.rows = cars
        self.my_db = Write_to_db()
        self.allService = self.my_db.build_query("", 3, "", 360)
        self.myFilter = []

    def on_enter(self):

        self.__init__()
        self.setup_table(self.allService)

    def setup_table(self, data):
        data_tables = MDDataTable(
            size_hint=(1, 0.6),
            use_pagination=True,
            column_data=[
                # ("", dp(1)),
                ("Vehicle", dp(30), self.sort_on_col_2),
                ("Mileage", dp(30)),
                ("Service", dp(30)),
                ("Date", dp(50), self.sort_on_col_3),
            ],
            row_data=[
                # The number of elements must match the length
                # of the `column_data` list.
                (f"{i[0]}",f"{i[1]}",f"{i[2]}",f"{i[3]}") for i in data ],
        )
        self.ids.box2.add_widget(data_tables)

    def sort_on_col_3(self, data):
        return zip(
            *sorted(
                enumerate(data),
                key=lambda l: l[1][3]
            )
        )

    def sort_on_col_2(self, data):
        return zip(
            *sorted(
                enumerate(data),
                key=lambda l: l[1][-1]
            )
        )

    def on_leave(self):
        # for count in self.vehicle_list:
        self.ids.box1.remove_widget(self.ids.box1.children[0])
        self.ids.box2.remove_widget(self.ids.box2.children[0])

    def set_vehicle(self, text_vehicle, text_service, flag):
        if flag == 0:
            self.ids.get_vehicle.text = text_vehicle
            text_service = self.ids.get_service.text
        else:
            self.ids.get_service.text = text_service
            text_vehicle = self.ids.get_vehicle.text

        print(f"{text_service} {text_vehicle}")
        if (text_service != "Select Service" and text_vehicle != "Select Vehicle"):
            print("NOT service or vehicle")
            self.myFilter = self.my_db.build_query(text_service, 2, text_vehicle, 360)
        elif (text_service != "Select Service" and text_vehicle == "Select Vehicle"):
            print("NOT service YES vehicle")
            self.myFilter = self.my_db.build_query(text_service, 1, "", 360)
        elif (text_service == "Select Service" and text_vehicle != "Select Vehicle"):
            print("Yes Service No vehilce")
            self.myFilter = self.my_db.build_query("", 3, text_vehicle, 360)
        else:
            print("I am here")
            self.myFilter = self.my_db.build_query("", 3, "", 360)
        self.ids.box2.remove_widget(self.ids.box2.children[0])
        self.setup_table(self.myFilter)
        self.menu.dismiss()

    def car_list(self):
        menu_items = [
            {
                "text":f"{i}",
                "viewclass": "OneLineListItem",
                "on_release": lambda x=f"{i}": self.set_vehicle(x,"",0),
            } for i in cars
        ]
        self.menu = MDDropdownMenu(
            caller=self.ids.get_service,
            items=menu_items,
            width_mult=4,
            border_margin=dp(24)
        )

        self.menu.open()

    def service_list(self):
        menu_items = [
            {
                "text":f"{keys}",
                "viewclass": "OneLineListItem",
                "on_release": lambda x=f"{keys}": self.set_vehicle("",x,1),
            } for keys in maintenance.keys()
        ]
        self.menu = MDDropdownMenu(
            caller=self.ids.get_vehicle,
            items=menu_items,
            width_mult=4,
            border_margin=dp(24)
        )

        self.menu.open()

class SetUpAlerts(Screen):
    pass


class ContentNavigationDrawer(MDScrollView):
    screen_manager = ObjectProperty()
    nav_drawer = ObjectProperty()

# Build the app

class MyApp(MDApp):


    def build(self):

        self.theme_cls.theme_style="Dark" # Set dark theme

        self.theme_cls.primary_palette = self.config.get("example","color")
        # self.theme_cls.primary_hue= self.config.get("example","hue")
        LabelBase.register(name='Hack',
                           fn_regular='Hack-Bold.ttf')
        LabelBase.register(name='Domestic',
                           fn_regular='Domestic_Manners.ttf')
        # Custom Settings Menu
        self.options
        self.use_kivy_settings = False

        my_string = StringProperty('')
        # setting = self.config.get('example', 'boolexample')
        KV = Builder.load_file('window_3.kv')
        return KV

    # Section to build the custom settings menu
    def build_config(self, config):
        config.setdefaults('example', {
            'boolexample': True,
            'color': 'Green',
            'path': 'json/maintenance.json'})

    def build_settings(self, settings):
        settings.add_json_panel('Panel Name',
                                self.config,
                                data=settings_json)


    def on_config_change(self, config, section,
                         key, value):
        self.theme_cls.primary_palette = self.config.get("example","color")
        # self.theme_cls.primary_hue= self.config.get("example","hue")

if __name__ == '__main__':

    MyApp().run()
