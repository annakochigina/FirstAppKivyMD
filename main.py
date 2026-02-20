from kivy.lang import Builder
from kivymd.app import MDApp
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton

KV = '''
MDScreen:
    md_bg_color: app.theme_cls.primary_color

    MDScrollView:
        MDBoxLayout:
            orientation: "vertical"
            padding: "20dp"
            spacing: "20dp"
            size_hint_y: None
            height: self.minimum_height

            MDLabel:
                text: "Калькулятор ЖКХ"
                halign: "center"
                theme_text_color: "Primary"
                font_style: "H5"
                size_hint_y: None
                height: self.texture_size[1]

            MDCard:
                orientation: "vertical"
                padding: "15dp"
                spacing: "15dp"
                size_hint_y: None
                height: self.minimum_height
                elevation: 2

                MDLabel:
                    text: "Электроэнергия"
                    theme_text_color: "Primary"
                    font_style: "Subtitle1"
                    size_hint_y: None
                    height: self.texture_size[1]

                MDTextField:
                    id: electricity_input
                    hint_text: "Количество кВт·ч"
                    input_filter: "float"
                    mode: "rectangle"
                    size_hint_y: None
                    height: "56dp"

                MDLabel:
                    text: "Тариф: 5.28 ₽/кВт·ч"
                    theme_text_color: "Secondary"
                    font_style: "Caption"
                    size_hint_y: None
                    height: self.texture_size[1]

            MDCard:
                orientation: "vertical"
                padding: "15dp"
                spacing: "15dp"
                size_hint_y: None
                height: self.minimum_height
                elevation: 2

                MDLabel:
                    text: "Холодная вода"
                    theme_text_color: "Primary"
                    font_style: "Subtitle1"
                    size_hint_y: None
                    height: self.texture_size[1]

                MDTextField:
                    id: cold_water_input
                    hint_text: "Количество м³"
                    input_filter: "float"
                    mode: "rectangle"
                    size_hint_y: None
                    height: "56dp"

                MDLabel:
                    text: "Тариф: 43.57 ₽/м³"
                    theme_text_color: "Secondary"
                    font_style: "Caption"
                    size_hint_y: None
                    height: self.texture_size[1]

            MDCard:
                orientation: "vertical"
                padding: "15dp"
                spacing: "15dp"
                size_hint_y: None
                height: self.minimum_height
                elevation: 2

                MDLabel:
                    text: "Отопление"
                    theme_text_color: "Primary"
                    font_style: "Subtitle1"
                    size_hint_y: None
                    height: self.texture_size[1]

                MDTextField:
                    id: heating_input
                    hint_text: "Площадь в м²"
                    input_filter: "float"
                    mode: "rectangle"
                    size_hint_y: None
                    height: "56dp"

                MDLabel:
                    text: "Тариф: 45.83 ₽/м²"
                    theme_text_color: "Secondary"
                    font_style: "Caption"
                    size_hint_y: None
                    height: self.texture_size[1]

            MDRaisedButton:
                text: "РАССЧИТАТЬ"
                size_hint_x: None
                width: "200dp"
                pos_hint: {"center_x": 0.5}
                on_release: app.calculate()

            MDCard:
                id: result_card
                orientation: "vertical"
                padding: "15dp"
                spacing: "10dp"
                size_hint_y: None
                height: self.minimum_height
                elevation: 4
                md_bg_color: app.get_light_color()

                MDLabel:
                    text: "Результаты расчета"
                    theme_text_color: "Primary"
                    font_style: "H6"
                    halign: "center"
                    size_hint_y: None
                    height: self.texture_size[1]

                # ПРОБЛЕМА 1 РЕШЕНА: Используем BoxLayout для лучшего контроля
                MDBoxLayout:
                    orientation: "vertical"
                    spacing: "8dp"
                    size_hint_y: None
                    height: self.minimum_height

                    # Строка с электроэнергией
                    MDBoxLayout:
                        orientation: "horizontal"
                        size_hint_y: None
                        height: "25dp"

                        MDLabel:
                            text: "Электроэнергия:"
                            theme_text_color: "Secondary"
                            size_hint_x: 0.6

                        MDLabel:
                            id: electricity_result
                            text: "0.00 ₽"
                            theme_text_color: "Primary"
                            halign: "right"
                            size_hint_x: 0.4

                    # Строка с холодной водой
                    MDBoxLayout:
                        orientation: "horizontal"
                        size_hint_y: None
                        height: "25dp"

                        MDLabel:
                            text: "Холодная вода:"
                            theme_text_color: "Secondary"
                            size_hint_x: 0.6

                        MDLabel:
                            id: cold_water_result
                            text: "0.00 ₽"
                            theme_text_color: "Primary"
                            halign: "right"
                            size_hint_x: 0.4

                    # Строка с отоплением
                    MDBoxLayout:
                        orientation: "horizontal"
                        size_hint_y: None
                        height: "25dp"

                        MDLabel:
                            text: "Отопление:"
                            theme_text_color: "Secondary"
                            size_hint_x: 0.6

                        MDLabel:
                            id: heating_result
                            text: "0.00 ₽"
                            theme_text_color: "Primary"
                            halign: "right"
                            size_hint_x: 0.4

                    # Разделитель
                    MDSeparator:
                        height: "1dp"
                        color: app.theme_cls.divider_color

                    # Строка с итогом - теперь на одной линии!
                    MDBoxLayout:
                        orientation: "horizontal"
                        size_hint_y: None
                        height: "30dp"  # Чуть выше для итога

                        MDLabel:
                            text: "ИТОГО:"
                            theme_text_color: "Primary"
                            font_style: "H6"
                            size_hint_x: 0.6

                        MDLabel:
                            id: total_result
                            text: "0.00 ₽"
                            theme_text_color: "Primary"
                            font_style: "H6"
                            halign: "right"
                            size_hint_x: 0.4
'''


class MainApp(MDApp):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.dialog = None

    def build(self):
        self.theme_cls.primary_palette = "BlueGray"
        self.theme_cls.accent_palette = "Teal"
        return Builder.load_string(KV)

    def get_light_color(self):
        color = self.theme_cls.primary_color.copy()
        for i in range(3):
            color[i] = min(1.0, color[i] + 0.2)
        color[3] = 0.3
        return color

    def calculate(self):
        try:
            electricity_text = self.root.ids.electricity_input.text.strip()
            cold_water_text = self.root.ids.cold_water_input.text.strip()
            heating_text = self.root.ids.heating_input.text.strip()

            if not electricity_text or not cold_water_text or not heating_text:
                self.show_error_dialog("Пожалуйста, заполните все поля")
                return

            electricity = float(electricity_text)
            cold_water = float(cold_water_text)
            heating = float(heating_text)

            if electricity < 0 or cold_water < 0 or heating < 0:
                self.show_error_dialog("Значения не могут быть отрицательными")
                return

            if electricity == 0 and cold_water == 0 and heating == 0:
                self.show_warning_dialog("Все значения равны нулю. Итоговая сумма будет 0 ₽")

            # Тарифы
            electricity_rate = 5.28
            cold_water_rate = 43.57
            heating_rate = 45.83

            electricity_sum = electricity * electricity_rate
            cold_water_sum = cold_water * cold_water_rate
            heating_sum = heating * heating_rate
            total_sum = electricity_sum + cold_water_sum + heating_sum

            self.root.ids.electricity_result.text = f"{electricity_sum:.2f} ₽"
            self.root.ids.cold_water_result.text = f"{cold_water_sum:.2f} ₽"
            self.root.ids.heating_result.text = f"{heating_sum:.2f} ₽"
            self.root.ids.total_result.text = f"{total_sum:.2f} ₽"

        except ValueError:
            self.show_error_dialog("Пожалуйста, введите только числа (используйте точку для дробей)")

    def show_error_dialog(self, message):
        if self.dialog:
            self.dialog.dismiss()

        self.dialog = MDDialog(title="Ошибка ввода",text=message,buttons=[MDFlatButton(text="Ок",
                    on_release=lambda x: self.dialog.dismiss())])
        self.dialog.open()

    def show_warning_dialog(self, message):
        dialog = MDDialog(title="Внимание", text=message, buttons=[MDFlatButton(text="ОК",
                        on_release=lambda x: dialog.dismiss())])
        dialog.open()


if __name__ == "__main__":
    MainApp().run()