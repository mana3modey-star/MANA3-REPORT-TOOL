import json
import os
from datetime import datetime

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class Mana3App(App):

    def build(self):
        self.title = "MANA3 REPORT TOOL"

        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=12
        )

        layout.add_widget(Label(
            text="[b]MANA3 REPORT TOOL[/b]",
            markup=True,
            font_size=25,
            size_hint_y=None,
            height=60
        ))

        self.subject = TextInput(
            hint_text="عنوان البلاغ",
            size_hint_y=None,
            height=50
        )

        self.details = TextInput(
            hint_text="اكتب تفاصيل البلاغ",
            multiline=True
        )

        layout.add_widget(self.subject)
        layout.add_widget(self.details)

        save_button = Button(
            text="حفظ البلاغ",
            size_hint_y=None,
            height=55
        )

        save_button.bind(on_press=self.save_report)
        layout.add_widget(save_button)

        self.status = Label(text="جاهز لاستقبال البلاغات")
        layout.add_widget(self.status)

        return layout

    def save_report(self, instance):
        if not self.subject.text.strip():
            self.status.text = "اكتب عنوان البلاغ أولا"
            return

        path = os.path.join(
            self.user_data_dir,
            "reports.json"
        )

        reports = []

        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                reports = json.load(f)

        report = {
            "title": self.subject.text,
            "details": self.details.text,
            "date": datetime.now().isoformat(),
            "status": "قيد المتابعة"
        }

        reports.append(report)

        with open(path, "w", encoding="utf-8") as f:
            json.dump(reports, f, ensure_ascii=False, indent=4)

        self.status.text = "تم حفظ البلاغ بنجاح"
        self.subject.text = ""
        self.details.text = ""


if __name__ == "__main__":
    Mana3App().run()
