
import customtkinter as ctk
from ..theme import CARD, PURPLE, TEXT
from ..agents.tool_agent import ToolAgent
from .sniffer_window import SnifferWindow

class ToolsWindow(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title('Alana Tools')
        self.geometry('700x600')
        self.configure(fg_color='#14141E')
        self.agent = ToolAgent()

        header = ctk.CTkLabel(self, text='Tools', text_color=TEXT, font=ctk.CTkFont(size=20, weight='bold'))
        header.pack(pady=10)

        self.scroll = ctk.CTkScrollableFrame(self, width=660, height=500, fg_color=CARD)
        self.scroll.pack(padx=20, pady=10, fill='both', expand=True)

        tools = [
            ('Packet Sniffer', self.open_sniffer),
            ('Zenmap (Nmap)', lambda: self._run('nmap', '-sV localhost')),
            ('Hping3', lambda: self._run('hping3', '--help')),
            ('Whois', lambda: self._run('whois', 'example.com')),
            ('Dig', lambda: self._run('dig', 'example.com')),
            ('Traceroute', lambda: self._run('traceroute', '8.8.8.8')),
            ('TShark', lambda: self._run('tshark', '-v')),
        ]
        for name, cb in tools:
            btn = ctk.CTkButton(self.scroll, text=name, command=cb, fg_color=PURPLE)
            btn.pack(fill='x', padx=12, pady=6)

        self.output = ctk.CTkTextbox(self, width=660, height=100, fg_color=CARD, text_color=TEXT)
        self.output.pack(padx=20, pady=(0,20))

    def _run(self, tool, args=''):
        rc, out, err = self.agent.run_tool(tool, args)
        self.output.delete('1.0', 'end')
        self.output.insert('end', out if out else err or f'Exit code {rc}')

    def open_sniffer(self):
        SnifferWindow(self)
