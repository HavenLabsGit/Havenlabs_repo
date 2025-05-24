from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDButton, MDButtonText  # Correct button import
from kivy.uix.image import Image  # Correct import for Image
import qrcode  # Correct import for qrcode module
import uuid
import os

class MicrogreensApp(MDApp):
    def build(self):
        self.screen = MDScreen()

        # Generate a unique ID (UUID)
        self.unique_id = str(uuid.uuid4())

        # Generate QR code
        self.qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
        self.qr.add_data(self.unique_id)
        self.qr.make(fit=True)

        # Create image
        self.img = self.qr.make_image(fill='black', back_color='white')
        self.img_path = f"qr_code_{self.unique_id}.png"
        self.img.save(self.img_path)

        # Display QR code in the app
        self.qr_image = Image(source=self.img_path)
        self.screen.add_widget(self.qr_image)

        # Add a button to export/save the QR code
        export_button = MDButton(
            MDButtonText(
            text="Re-Generate QR Code"),
            size_hint=(None, None),
            pos_hint={"center_x": 0.5, "center_y": 0.2},
            on_press=self.export_qr_code
        )
        self.screen.add_widget(export_button)

        return self.screen

    def export_qr_code(self, instance):
        # Ask for the directory to save the QR code (in this example, we use the current directory)
        save_path = os.path.join(os.getcwd(), f"qr_code_{self.unique_id}_exported.png")

        # Save the QR code as a PNG file to the chosen location
        self.img.save(save_path)

        # Optionally, you can display a message or feedback to the user
        print(f"QR Code exported and saved to: {save_path}")

if __name__ == "__main__":
    MicrogreensApp().run()
