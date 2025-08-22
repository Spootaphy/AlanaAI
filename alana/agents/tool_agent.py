
import subprocess, shlex, os, sys
from pathlib import Path

ALLOWLIST = {
    'nmap': ['nmap'],
    'zenmap': ['zenmap'],
    'hping3': ['hping3'],
    'dig': ['dig'],
    'whois': ['whois'],
    'traceroute': ['traceroute', 'tracert'],
    'tshark': ['tshark'],  # CLI Wireshark
}

class ToolAgent:
    def __init__(self):
        self.env = os.environ.copy()

    def run_tool(self, tool:str, args:str=''):
        if tool not in ALLOWLIST:
            return (1, f'Tool {tool} not allowed.', '')
        # find available binary
        bins = ALLOWLIST[tool]
        exe = None
        for b in bins:
            path = shutil.which(b) if 'shutil' in sys.modules else None
            if not path:
                import shutil as _sh
                path = _sh.which(b)
            if path:
                exe = path; break
        if not exe:
            return (1, f'{tool} not installed on this system.', '')
        cmd = exe + (' ' + args if args else '')
        try:
            p = subprocess.run(shlex.split(cmd), capture_output=True, text=True, env=self.env, timeout=600)
            return (p.returncode, p.stdout, p.stderr)
        except Exception as e:
            return (1, '', str(e))
