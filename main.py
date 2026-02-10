import threading

from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty, DictProperty
from kivy.clock import Clock

from utils.gemini_chat import (
    get_gemini_reply,
    extract_crop_values,
    explain_crop
)
from utils.crop_predict import predict_crop
from utils.voice_input import listen
from utils.voice_output import speak


class ChatBubble(BoxLayout):
    text = StringProperty("")
    sender = StringProperty("bot")
    bubble_pos = DictProperty({})

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bubble_pos = {"right": 1} if self.sender == "user" else {"left": 1}


class AgriChatBot(MDApp):

    def build(self):
        self.theme_cls.primary_palette = "Green"
        return Builder.load_file("chatbot.kv")

    def send_message(self):
        message = self.root.ids.user_input.text.strip()
        if not message:
            return

        self.add_message(message, "user")
        self.root.ids.user_input.text = ""

        threading.Thread(
            target=self.process_message,
            args=(message,),
            daemon=True
        ).start()

    def process_message(self, message):
        try:
            values = extract_crop_values(message)

            if values:
                N, P, K, temp, hum, ph, rain = values

                crop = predict_crop(N, P, K, temp, hum, ph, rain)

                reason = explain_crop(
                    crop, N, P, K, temp, hum, ph, rain
                )

                reply = f"🌱 Recommended Crop: {crop}\n\n📖 Reason:\n{reason}"
            else:
                reply = get_gemini_reply(message)

        except Exception as e:
            reply = "❌ Sorry, I couldn't understand that. Please try again."

        # Voice output (background)
        threading.Thread(
            target=speak,
            args=(reply,),
            daemon=True
        ).start()

        Clock.schedule_once(lambda dt: self.add_message(reply, "bot"))

    def add_message(self, text, sender):
        bubble = ChatBubble(text=text, sender=sender)
        self.root.ids.chat_list.add_widget(bubble)

    def voice_input(self):
        def _listen():
            text = listen()
            if text:
                Clock.schedule_once(
                    lambda dt: setattr(self.root.ids.user_input, "text", text)
                )

        threading.Thread(target=_listen, daemon=True).start()


AgriChatBot().run()
