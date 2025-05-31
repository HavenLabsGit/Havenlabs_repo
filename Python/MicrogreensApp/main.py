#!/usr/bin/env python3
from influxdb_client.domain import mosaic_view_properties
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.metrics import dp, sp
from kivy.core.text import LabelBase
from kivy.properties import StringProperty, ColorProperty
from kivy.uix.settings import ScrollView, SettingOptions
from kivy.clock import Clock
from kivy.utils import get_color_from_hex

from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel, MDIcon
from kivymd.app import MDApp
# from kivymd.tools.hotreload.app import MDApp
from kivymd.uix.screenmanager import MDScreenManager

from kivymd.uix.menu import MDDropdownMenu
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.screen import MDScreen
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.button import MDIconButton, MDFabButton
from kivymd.uix.pickers import MDModalDatePicker
from kivymd.uix.responsivelayout import MDResponsiveLayout
from kivymd.uix.snackbar import MDSnackbar, MDSnackbarSupportingText, MDSnackbarText, MDSnackbarCloseButton
from kivymd.uix.navigationdrawer import MDNavigationDrawerItem, MDNavigationDrawerItemTrailingText
from influx_query import *
from kivy.uix.widget import Widget
from kivy.core.window import Window

# Global list

sprouts = ["Arugula", "Broccoli","Rainbow Raddish", "Dwarf Gray Sugar Peas", "Speckled Peas", "Sulforaphane Mix", "Black Quinoa", "Red Swiss Chard", "Yellow Mustard", "Crimson Lentils", "Purple Kohirabi", "Red Cabbage"]
version =["A", "B", "C", "D", "E", "F", "G"]

class Growing(Screen):

    # The constructor initializes the Harvest screen, setting up a placeholder for the date.
    def __init__(self, **kw):
        self.date = ""  # Initialize the date as an empty string.
        super().__init__(**kw)  # Calls the parent constructor to initialize the Screen.

    def on_leave(self, *args):

        self.ids.date_btn.shadow_color= "olive"
        self.ids.harvest_card.shadow_color = "olive"
        # self.ids.harvest_height.text_color = "olive"
        # self.ids.harvest_weight.text_color = "olive"
        self.ids.uuid.text_color = "olive"
        return super().on_enter(*args) # Ensure correct superclass method is called.


    #============================================================
    # Function:
    # sendit: Writes a value to the database if a date has been set.
    #
    # This function checks if the date is not empty and then writes the
    def sendit(self):
        microgreen = self.ids.display.text
        cultivar = ""
        seed_weight = 0
        water_ph= 0
        uuid = ""
         # Try to get values from user input and convert to integer.
        try:
            seed_weight = float(self.ids.seed_weight.text)
        except:
            pass # Ignore if conversion fails

         # Try to get values from user input and convert to integer.
        try:
            water_ph = float(self.ids.water_ph.text)
        except:
            pass # Ignore if conversion fails
        # Determine the cultivar based on the icon
        cultivar_dict = {
            "alpha-a": "A", "alpha-b": "B", "alpha-c": "C",
            "alpha-d": "D", "alpha-e": "E", "alpha-f": "F", "alpha-g": "G"
        }
        cultivar = cultivar_dict.get(self.ids.varriant.icon, "")
        uuid = self.ids.uuid.text

        write = Write_to_db()  # Create an instance of the Write_to_db class for database operations.

        # Ensure necessary fields are filled before writing to the database
        if self.date != "" and cultivar != "" and seed_weight != ""  and uuid != "" and microgreen != "Pick Sprout":
            self.on_leave()
            self.open_snackbar()
            write.write_influx(microgreen, cultivar, "Seed Weight", seed_weight, self.date, uuid)
            write.write_influx(microgreen, cultivar, "PH", water_ph, self.date, uuid)

        else:
        # If any necessary field is missing, display errors
            self._handle_missing_data(seed_weight, cultivar, uuid, microgreen)

    # Helper function to handle missing data (field validation feedback)
    def _handle_missing_data(self, weight, cultivar, uuid, microgreen):
        if uuid == "":
            self.ids.uuid.text_color = "red"  # Show error if no weight entered
        if not self.date:
            self.ids.date_btn.shadow_color = "red"  # Show error if no date
        if cultivar == "" or microgreen == "Pick Sprout":
            self.ids.harvest_card.shadow_color = "red"  # Show error if no cultivar
        if weight == 0:
            self.ids.weight_text.text_color = "red"  # Show error if no weight entered
    #============================================================
    # open_snackbar: Displays a Snackbar to notify the user that data is being saved.
    #
    # A Snackbar is a short message that provides feedback to the user. This
    # one notifies the user that the data is being saved.
    def open_snackbar(self):
        MDSnackbar(
            MDSnackbarText(
                text="Saved to Influx",
            ),
        #     MDSnackbarCloseButton(
        #     icon="close",
        #     ),
        #     pos_hint={"center_y": 0.5}
        # ),
            y=dp(24),
            pos_hint={"center_x": 0.5},
            size_hint_x=0.5,
        ).open()

    #============================================================
    # CALENDAR SECTION
    # These functions handle the events from the date picker dialog.
    #

    # on_select_day: This is called when a day is selected from the date picker.
    #
    # It dismisses the date picker and shows a snackbar with the selected day.
    def on_select_day(self, instance_date_picker, number_day):
        instance_date_picker.dismiss()  # Close the date picker after selection.
        MDSnackbar(
            MDSnackbarSupportingText(
                text=f"The selected day is {number_day}",  # Display the selected day in the snackbar.
            ),
            y=dp(24),  # Positioning for the snackbar.
            orientation="horizontal",  # Horizontal orientation for the text.
            pos_hint={"center_x": 0.5},  # Centered horizontally.
            size_hint_x=0.5,  # Width of the snackbar.
            background_color="olive"  # Background color for the snackbar.
        ).open()  # Open the snackbar to show the selected date.

    # on_cancel: This is called when the user cancels the date picker.
    #
    # It simply dismisses (closes) the date picker.
    def on_cancel(self, instance_date_picker):
        instance_date_picker.dismiss()  # Close the date picker.

    # on_ok: This is called when the user confirms the selected date in the date picker.
    #
    # It sets the label with the selected date and dismisses the date picker.
    def on_ok(self, instance_date_picker):
        # Get the selected date in the format '2025-01-01'
        self.date = str(instance_date_picker.get_date()[0])

        # Parse the date string into a datetime object
        date_obj = datetime.strptime(self.date, "%Y-%m-%d")
        # Function to add ordinal suffixes to the day
        def get_day_suffix(day):
            if 10 <= day % 100 <= 20:  # Special case for 11th, 12th, 13th, etc.
                return f"{day}th"
            else:
                suffix = {1: 'st', 2: 'nd', 3: 'rd'}.get(day % 10, 'th')
                return f"{day}{suffix}"

        # Format the date in "January 1st, 2025" format
        formatted_date = date_obj.strftime(f"%B {get_day_suffix(date_obj.day)}, %Y")

        # Update the label with the formatted date
        self.ids.dateLabel.text = formatted_date    # show_date_picker: This function opens the date picker dialog.

        instance_date_picker.dismiss()  # Close the date picker.
        self.ids.date_btn.shadow_color= "olive"
    #
    # It binds the OK and Cancel actions to the respective functions (on_ok and on_cancel).
    def show_date_picker(self, *args):
        date_dialog = MDModalDatePicker()  # Create an instance of the MDModalDatePicker.
        date_dialog.bind(on_ok=self.on_ok)  # Bind the OK action to the on_ok function.
        date_dialog.bind(on_cancel=self.on_cancel)  # Bind the Cancel action to the on_cancel function.
        date_dialog.open()  # Open the date picker dialog to allow the user to select a date.

    # Show a list of available microgreens for selection
    def show_list_greens(self, item):
        microgreen_selection = [
            {
                "text": f"{i}",
                "on_release": lambda x=f"{i}": self.menu_callback(x, item),
           } for i in sprouts
        ]
        self.menu = MDDropdownMenu(caller=item, items=microgreen_selection)
        self.menu.hor_growth = "left"
        self.menu.open()
        self.ids.harvest_card.shadow_color = "olive"

    # Show a list of version options for selection
    def show_list_version(self, item):
        version_selection = [
            {
                "text": f"{i}",
                "on_release": lambda x=f"{i}": self.menu_callback(x, item),
            } for i in version
        ]
        self.menu = MDDropdownMenu(caller=item, items=version_selection)
        self.menu.open()
        self.ids.harvest_card.shadow_color = "olive"

    # Menu callback to handle item selection and update appropriate fields
    def menu_callback(self, text_item, item):
        cultivar_dict = {
            "A": "alpha-a", "B": "alpha-b", "C": "alpha-c", "D": "alpha-d",
            "E": "alpha-e", "F": "alpha-f", "G": "alpha-g"
        }
        if text_item in cultivar_dict:
            self.ids.varriant.icon = cultivar_dict[text_item]
        else:
            self.ids.display.text = text_item  # Update microgreen selection label

        # Close the dropdown menu after selection
        if self.menu:
            self.menu.dismiss()  # Dismiss the menu

    def uuid_clear(self):
        self.ids.uuid.text = ""

    def ph_clear(self):
        self.ids.water_ph.text = ""

    def weight_clear(self):
        self.ids.seed_weight.text = ""

class DrawerLabel(MDBoxLayout):
    icon = StringProperty()
    text = StringProperty()


class DrawerItem(MDNavigationDrawerItem):
    icon = StringProperty()
    text = StringProperty()
    trailing_text = StringProperty()
    trailing_text_color = ColorProperty()

    _trailing_text_obj = None

    def on_trailing_text(self, instance, value):
        self._trailing_text_obj = MDNavigationDrawerItemTrailingText(
            text=value,
            theme_text_color="Custom",
            text_color=self.trailing_text_color,
        )
        self.add_widget(self._trailing_text_obj)

    def on_trailing_text_color(self, instance, value):
        self._trailing_text_obj.text_color = value
#==========================================================================#
#******************************* Classes **********************************#
#==========================================================================#


#==========================================================================#
# The Harvest class is a subclass of Screen in KivyMD. It contains functions
# that handle various operations related to the microgreen harvest, including
# managing dates and saving measurements to the database.
#
# __init__: Initializes the class with an empty date.
# on_select_day: Handles the day selection event from the date picker.
# on_cancel: Handles the cancel event for the date picker.
# on_ok: Handles the "OK" event, sets the selected date in the label.
# show_date_picker: Opens the date picker dialog.
# sendit: Writes data (e.g., weight) to the database.
# open_snackbar: Displays a snackbar message to indicate progress or feedback.
#==========================================================================#
class Harvest(Screen):

    # The constructor initializes the Harvest screen, setting up a placeholder for the date.
    def __init__(self, **kw):
        self.date = ""  # Initialize the date as an empty string.
        super().__init__(**kw)  # Calls the parent constructor to initialize the Screen.

    def on_leave(self, *args):

        self.ids.date_btn.shadow_color= "olive"
        self.ids.harvest_card.shadow_color = "olive"
        self.ids.harvest_height.text_color = "olive"
        self.ids.harvest_weight.text_color = "olive"
        self.ids.uuid.text_color= "olive"
        return super().on_enter(*args) # Ensure correct superclass method is called.


    #============================================================
    # Function:
    # sendit: Writes a value to the database if a date has been set.
    #
    # This function checks if the date is not empty and then writes the
    # "Arugula" harvest weight data to the database (with a predefined weight of "90").
    def sendit(self):
        microgreen = self.ids.display.text
        cultivar = ""
        harvest_weight = 0
        harvest_height = 0
        uuid = ""
        # Try to get values from user input and convert to integer
        try:
            harvest_weight = float(self.ids.harvest_weight.text)
        except:
            pass # Ignore if conversion fails


         # Try to get values from user input and convert to integer
        try:
            harvest_height = float(self.ids.harvest_height.text)
        except:
            pass # Ignore if conversion fails

        # Determine the cultivar based on the icon
        cultivar_dict = {
            "alpha-a": "A", "alpha-b": "B", "alpha-c": "C",
            "alpha-d": "D", "alpha-e": "E", "alpha-f": "F", "alpha-g": "G"
        }
        cultivar = cultivar_dict.get(self.ids.varriant.icon, "")

        write = Write_to_db()  # Create an instance of the Write_to_db class for database operations.

        uuid = self.ids.uuid.text
        # Ensure necessary fields are filled before writing to the database
        if self.date != "" and cultivar != "" and harvest_weight != "" and harvest_height != "" and uuid != "" and microgreen != "Pick Sprout":
            self.on_leave()
            self.open_snackbar()
            write.write_influx(microgreen, cultivar, "Harvest Weight", harvest_weight, self.date, uuid)
            write.write_influx(microgreen, cultivar, "Harvest Height", harvest_height, self.date, uuid)
        else:
        # If any necessary field is missing, display errors
            self._handle_missing_data(harvest_height, harvest_weight, cultivar, uuid, microgreen)

    # Helper function to handle missing data (field validation feedback)
    def _handle_missing_data(self, height, weight, cultivar, uuid, microgreen):
        if not self.date:
            self.ids.date_btn.shadow_color = "red"  # Show error if no date
        if cultivar == "" or microgreen == "Pick Sprout":
            self.ids.harvest_card.shadow_color = "red"  # Show error if no cultivar
        if height == 0:
            self.ids.height_text.text_color = "red"  # Show error if no height entered
        if weight == 0:
            self.ids.weight_text.text_color = "red"  # Show error if no weight entered
        if uuid == "":
            self.ids.uuid.text_color = "red"  # Show error if no weight entered

    #============================================================
    # open_snackbar: Displays a Snackbar to notify the user that data is being saved.
    #
    # A Snackbar is a short message that provides feedback to the user. This
    # one notifies the user that the data is being saved.
    def open_snackbar(self):
        MDSnackbar(
            MDSnackbarText(
                text="Saved to Influx",
            ),
        #     MDSnackbarCloseButton(
        #     icon="close",
        #     ),
        #     pos_hint={"center_y": 0.5}
        # ),
            y=dp(24),
            pos_hint={"center_x": 0.5},
            size_hint_x=0.5,
        ).open()

    #============================================================
    # CALENDAR SECTION
    # These functions handle the events from the date picker dialog.
    #

    # on_select_day: This is called when a day is selected from the date picker.
    #
    # It dismisses the date picker and shows a snackbar with the selected day.
    def on_select_day(self, instance_date_picker, number_day):
        instance_date_picker.dismiss()  # Close the date picker after selection.
        MDSnackbar(
            MDSnackbarSupportingText(
                text=f"The selected day is {number_day}",  # Display the selected day in the snackbar.
            ),
            y=dp(24),  # Positioning for the snackbar.
            orientation="horizontal",  # Horizontal orientation for the text.
            pos_hint={"center_x": 0.5},  # Centered horizontally.
            size_hint_x=0.5,  # Width of the snackbar.
            background_color="olive"  # Background color for the snackbar.
        ).open()  # Open the snackbar to show the selected date.

    # on_cancel: This is called when the user cancels the date picker.
    #
    # It simply dismisses (closes) the date picker.
    def on_cancel(self, instance_date_picker):
        instance_date_picker.dismiss()  # Close the date picker.

    # on_ok: This is called when the user confirms the selected date in the date picker.
    #
    # It sets the label with the selected date and dismisses the date picker.
    def on_ok(self, instance_date_picker):
        # Get the selected date in the format '2025-01-01'
        self.date = str(instance_date_picker.get_date()[0])

        # Parse the date string into a datetime object
        date_obj = datetime.strptime(self.date, "%Y-%m-%d")
        # Function to add ordinal suffixes to the day
        def get_day_suffix(day):
            if 10 <= day % 100 <= 20:  # Special case for 11th, 12th, 13th, etc.
                return f"{day}th"
            else:
                suffix = {1: 'st', 2: 'nd', 3: 'rd'}.get(day % 10, 'th')
                return f"{day}{suffix}"

        # Format the date in "January 1st, 2025" format
        formatted_date = date_obj.strftime(f"%B {get_day_suffix(date_obj.day)}, %Y")

        # Update the label with the formatted date
        self.ids.dateLabel.text = formatted_date    # show_date_picker: This function opens the date picker dialog.

        instance_date_picker.dismiss()  # Close the date picker.
        self.ids.date_btn.shadow_color= "olive"
    #
    # It binds the OK and Cancel actions to the respective functions (on_ok and on_cancel).
    def show_date_picker(self, *args):
        date_dialog = MDModalDatePicker()  # Create an instance of the MDModalDatePicker.
        date_dialog.bind(on_ok=self.on_ok)  # Bind the OK action to the on_ok function.
        date_dialog.bind(on_cancel=self.on_cancel)  # Bind the Cancel action to the on_cancel function.
        date_dialog.open()  # Open the date picker dialog to allow the user to select a date.

    # Show a list of available microgreens for selection
    def show_list_greens(self, item):
        microgreen_selection = [
            {
                "text": f"{i}",
                "on_release": lambda x=f"{i}": self.menu_callback(x, item),
            } for i in sprouts
        ]
        self.menu = MDDropdownMenu(caller=item, items=microgreen_selection)
        self.menu.hor_growth = "left"
        self.menu.open()
        self.ids.harvest_card.shadow_color = "olive"

    # Show a list of version options for selection
    def show_list_version(self, item):
        version_selection = [
            {
                "text": f"{i}",
                "on_release": lambda x=f"{i}": self.menu_callback(x, item),
            } for i in version
        ]
        self.menu = MDDropdownMenu(caller=item, items=version_selection)
        self.menu.open()
        self.ids.harvest_card.shadow_color = "olive"

    # Menu callback to handle item selection and update appropriate fields
    def menu_callback(self, text_item, item):
        cultivar_dict = {
            "A": "alpha-a", "B": "alpha-b", "C": "alpha-c", "D": "alpha-d",
            "E": "alpha-e", "F": "alpha-f", "G": "alpha-g"
        }
        if text_item in cultivar_dict:
            self.ids.varriant.icon = cultivar_dict[text_item]
        else:
            self.ids.display.text = text_item  # Update microgreen selection label

        # Close the dropdown menu after selection
        if self.menu:
            self.menu.dismiss()  # Dismiss the menu

    def uuid_clear(self):
        self.ids.uuid.text = ""

    def height_clear(self):
        self.ids.harvest_height.text = ""

    def wieght_clear(self):
        self.ids.harvest_weight.text = ""

class MyApp(MDApp):

    def build(self):
        # Window.size = (420, 934)
        self.theme_cls.theme_style="Dark" # Set dark theme
        self.theme_cls.primary_palette = "Olive"
        self.theme_cls.primary_color = get_color_from_hex("#ffdfaf")
        # Register custom font
        LabelBase.register(name="etBembo",
                           fn_regular="ETBembo_DisplayItalic.otf")
        self.theme_cls.font_styles["etBembo"] = {
        "large": {"line-height": 1.64, "font-name": "etBembo", "font-size": sp(Window.width * 0.05)},
        "medium": {"line-height": 1.52, "font-name": "etBembo", "font-size": sp(Window.width * 0.04)},
        "small": {"line-height": 1.44, "font-name": "etBembo", "font-size": sp(Window.width * 0.03)},
        }
        kv = Builder.load_file('mykv.kv')
        return kv

if __name__ == '__main__':

    MyApp().run()
