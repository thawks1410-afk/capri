from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

class CapriApp(App):
    def build(self):
        self.title = 'Capri Android'
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        self.label = Label(text='Yo! Sou a Capri no Android.', font_size=20, size_hint=(1, 0.2))
        layout.add_widget(self.label)
        
        self.chat_history = TextInput(text='[Capri]: Sistema inicializado.\n', readonly=True, size_hint=(1, 0.6))
        layout.add_widget(self.chat_history)
        
        input_layout = BoxLayout(orientation='horizontal', size_hint=(1, 0.2), spacing=5)
        self.user_input = TextInput(hint_text='Digite sua mensagem...', multiline=False)
        input_layout.add_widget(self.user_input)
        
        send_btn = Button(text='Enviar', size_hint=(0.3, 1))
        send_btn.bind(on_press=self.send_message)
        input_layout.add_widget(send_btn)
        
        layout.add_widget(input_layout)
        return layout

    def send_message(self, instance):
        text = self.user_input.text.strip()
        if text:
            self.chat_history.text += f'\n[Você]: {text}\n[Capri]: Ainda sou um protótipo básico aqui no Android, mas te ouvi!'
            self.user_input.text = ''

if __name__ == '__main__':
    CapriApp().run()
