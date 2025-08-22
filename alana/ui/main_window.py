
import customtkinter as ctk
from ..theme import init_theme, BG_DARK, CARD, PURPLE, TEXT, SUBTEXT, ACCENT_OK, ACCENT_STOP
from ..utils.speech import Speaker
from ..agents.web_agent import WebAgent
from ..agents.ui_agent import UIAgent
from ..trusted import LOGO_MAP
import os

class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        init_theme()
        self.title('Alana — Local AI Assistant')
        self.geometry('1100x720')
        self.configure(fg_color=BG_DARK)

        self.ui_agent = UIAgent()
        self.speaker = Speaker()

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=160, fg_color='#1C1C28')
        self.sidebar.pack(side='left', fill='y')
        self._sidebar_buttons()

        # Header
        self.header = ctk.CTkFrame(self, fg_color=BG_DARK)
        self.header.pack(side='top', fill='x', padx=10, pady=10)
        self.hotword_label = ctk.CTkLabel(self.header, text="Listening for 'Hey Alana'...", text_color=PURPLE)
        self.hotword_label.pack(side='left', padx=10)
        self.orb = ctk.CTkCanvas(self.header, width=22, height=22, bg=BG_DARK, highlightthickness=0)
        self.orb.pack(side='right', padx=10)
        self._orb_phase = 0
        self.after(60, self._animate_orb)

        # Chat area
        self.chat = ctk.CTkTextbox(self, fg_color=CARD, text_color=TEXT, width=780, height=520)
        self.chat.place(x=180, y=80)
        self.chat.insert('end', 'Alana: Hello. How can I help?\n')
        self.chat.configure(state='disabled')

        # Source logos row
        self.logo_row = ctk.CTkFrame(self, fg_color=BG_DARK)
        self.logo_row.place(x=180, y=50)

        # Command bar
        self.entry = ctk.CTkEntry(self, placeholder_text='Type a command...', width=780)
        self.entry.place(x=180, y=620)
        self.send_btn = ctk.CTkButton(self, text='Send', command=self._on_send, fg_color=PURPLE)
        self.send_btn.place(x=970, y=618)

        self.web_agent = WebAgent()

    def _sidebar_buttons(self):
        for i, (label, cmd) in enumerate([('Chat', None), ('Tools', self._open_tools), ('Logs', None), ('Settings', None)]):
            btn = ctk.CTkButton(self.sidebar, text=label, fg_color=('#3A2A5A' if label=='Chat' else '#2A2A3A'),
                                hover_color='#4A3A7A', command=cmd)
            btn.pack(fill='x', padx=10, pady=8)

    def _animate_orb(self):
        self._orb_phase = (self._orb_phase + 1) % 100
        self.orb.delete('all')
        # pulse between dim and bright purple
        intensity = 80 + int(75 * (1 + __import__('math').sin(self._orb_phase/10)) /2)
        color = f'#{intensity:02x}3C{200:02x}'
        self.orb.create_oval(2,2,20,20, fill=color, outline='')
        self.after(60, self._animate_orb)

    def _open_tools(self):
        from .tools_window import ToolsWindow
        ToolsWindow(self)

    def _set_sources(self, keys):
        for w in self.logo_row.winfo_children():
            w.destroy()
        for key in keys:
            file = LOGO_MAP.get(key)
            if not file: continue
            path = os.path.join('assets','logos', file)
            if os.path.exists(path):
                img = ctk.CTkImage(light_image=None, dark_image=None, size=(20,20))
            # We can't easily load images without PIL in CTk here; keeping placeholders via small labels
            lab = ctk.CTkLabel(self.logo_row, text=key.capitalize(), text_color=SUBTEXT)
            lab.pack(side='left', padx=6)

    def _append_chat(self, who, text):
        self.chat.configure(state='normal')
        self.chat.insert('end', f"{who}: {text}\n")
        self.chat.see('end')
        self.chat.configure(state='disabled')

    def _on_send(self):
        text = self.entry.get().strip()
        if not text: return
        self._append_chat('You', text)
        self.entry.delete(0, 'end')
        # Fake pipeline
        self.ui_agent.set_busy(True)
        res = self.web_agent.search(text)
        self._set_sources(self.web_agent.sources_used)
        reply = 'Right away, sir. (stub reply)'
        self._append_chat('Alana', reply)
        self.speaker.speak(reply)
        self.ui_agent.set_busy(False)

def run():
    app = MainApp()
    app.mainloop()
