
import customtkinter as ctk
from ..theme import CARD, PURPLE, ACCENT_OK, ACCENT_STOP, TEXT, SUBTEXT
import threading
try:
    from scapy.all import sniff, TCP, UDP, ICMP
except Exception:
    sniff = None; TCP=None; UDP=None; ICMP=None

class SnifferWindow(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title('Packet Sniffer')
        self.geometry('900x600')
        self.configure(fg_color='#14141E')
        self.capturing = False
        self._thread = None
        self._packets = []

        top = ctk.CTkFrame(self, fg_color='#14141E')
        top.pack(fill='x', padx=10, pady=10)
        self.start_btn = ctk.CTkButton(top, text='Start', fg_color=PURPLE, command=self.start)
        self.stop_btn = ctk.CTkButton(top, text='Stop', fg_color=PURPLE, command=self.stop)
        self.save_btn = ctk.CTkButton(top, text='Save PCAP', fg_color=PURPLE, command=self.save_pcap)
        self.status = ctk.CTkLabel(top, text='● Stopped', text_color=ACCENT_STOP)
        self.filter = ctk.CTkEntry(top, placeholder_text='BPF Filter: tcp or udp')
        for w in (self.start_btn,self.stop_btn,self.save_btn,self.status,self.filter):
            w.pack(side='left', padx=6)

        self.table = ctk.CTkTextbox(self, fg_color=CARD, text_color=TEXT, width=860, height=420)
        self.table.pack(padx=20, pady=10)

        exp = ctk.CTkFrame(self, fg_color='#14141E')
        exp.pack(fill='x', padx=10)
        self.export_json = ctk.CTkButton(exp, text='Export JSON', fg_color=PURPLE, command=lambda: self._export('json'))
        self.export_csv = ctk.CTkButton(exp, text='Export CSV', fg_color=PURPLE, command=lambda: self._export('csv'))
        self.export_txt = ctk.CTkButton(exp, text='Export TXT', fg_color=PURPLE, command=lambda: self._export('txt'))
        for b in (self.export_json,self.export_csv,self.export_txt):
            b.pack(side='left', padx=6, pady=8)

    def start(self):
        if self.capturing or sniff is None:
            self.status.configure(text='● Error/Unavailable', text_color=ACCENT_STOP)
            return
        self.capturing = True
        self.status.configure(text='● Active', text_color=ACCENT_OK)
        self.table.delete('1.0','end')
        flt = self.filter.get().strip() or 'tcp or udp'
        self._thread = threading.Thread(target=self._capture, args=(flt,), daemon=True)
        self._thread.start()

    def stop(self):
        self.capturing = False
        self.status.configure(text='● Stopped', text_color=ACCENT_STOP)

    def _capture(self, flt):
        def _on_pkt(pkt):
            if not self.capturing: return False
            proto = 'OTHER'
            if TCP and pkt.haslayer(TCP): proto='TCP'
            elif UDP and pkt.haslayer(UDP): proto='UDP'
            elif ICMP and pkt.haslayer(ICMP): proto='ICMP'
            line = f"{pkt.time:.2f}\t{pkt.src if hasattr(pkt,'src') else ''}\t{pkt.dst if hasattr(pkt,'dst') else ''}\t{proto}\t{len(pkt)}"
            self._packets.append(line)
            self.table.insert('end', line + '\n')
            self.table.see('end')
        sniff(filter=flt, prn=_on_pkt, store=False, stop_filter=lambda x: not self.capturing)

    def save_pcap(self):
        # Minimal placeholder
        from tkinter import filedialog
        path = filedialog.asksaveasfilename(defaultextension='.pcap')
        if not path: return
        # Real PCAP saving would require wrpcap; omitted for brevity
        with open(path, 'w') as f:
            f.write('\n'.join(self._packets))

    def _export(self, fmt):
        from tkinter import filedialog
        ext = '.'+fmt
        path = filedialog.asksaveasfilename(defaultextension=ext)
        if not path: return
        with open(path, 'w') as f:
            if fmt=='csv':
                f.write('time,src,dst,proto,length\n')
                for line in self._packets:
                    parts = line.split('\t')
                    f.write(','.join(parts) + '\n')
            elif fmt=='json':
                import json
                rows=[]
                for line in self._packets:
                    t,src,dst,proto,length = (line.split('\t')+['','','','',''])[:5]
                    rows.append({'time':t,'src':src,'dst':dst,'proto':proto,'length':length})
                f.write(json.dumps(rows, indent=2))
            else:
                f.write('\n'.join(self._packets))
