
import zipfile, os, shutil
from pathlib import Path

class PackageAgent:
    def zip_to_desktop(self, src_folder:str, name:str='alana_package.zip'):
        desktop = Path.home() / 'Desktop'
        desktop.mkdir(exist_ok=True)
        zip_path = desktop / name
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
            for root, _, files in os.walk(src_folder):
                for f in files:
                    fp = os.path.join(root, f)
                    rel = os.path.relpath(fp, src_folder)
                    z.write(fp, rel)
        return str(zip_path)
