# chromiumsdk - simple tool similar to npm init but for creating chrome extensions
import os
import json
import sys
import argparse
from pathlib import Path
import subprocess
import time
import random
from PIL import Image


def main():
    # we need to get info
    parentfolder = Path.cwd()
    extensionname = input("Enter the name of your extension (or default of working dir name): ") or parentfolder.name
    description = input("Enter a description for your extension: ")
    version = input("Enter the version of your extension (default: 1.0): ") or "1.0"
    print(f"Creating extension '{extensionname}' with description '{description}' and version '{version}'...")
    print("This will create a template extension for you to start with.")
    print("ARE YOU SURE? (y/n)")
    confirm = input().lower() or 'y'
    if confirm != 'y':
        print("Aborting.")
        sys.exit(0)
    print("Creating extension...")
    # create folder
    extensionfolder = Path(extensionname)
    extensionfolder.mkdir(exist_ok=True)
    
    # create manifest.json in the folder
    manifest = {
        "name": extensionname,
        "description": description,
        "version": version,
        "manifest_version": 3,
        "action": {
            "default_popup": f"main.html",
            "default_icon": f"icon.png"
        }
    }
    with open(extensionfolder / "manifest.json", "w") as f:
        json.dump(manifest, f, indent=2)

    #icon
    iconsize = 512
    icon = Image.new('RGB', (iconsize, iconsize), 'black')
    icon.save(extensionfolder / f"icon.png")
    
    # create main.html
    with open(extensionfolder / "main.html", "w") as f:
        f.write(f"""<html>
  <body>
    <h1>Example</h1>
    <script src="popup.js"></script>
  </body>
</html>""")
    
    # create popup.js
    with open(extensionfolder / "popup.js", "w") as f:
        f.write("""alert("Popup!");""")
    
    print(f"Extension '{extensionname}' created successfully in folder '{extensionfolder}'."
          " You can load it in Chrome by going to chrome://extensions and enabling Developer mode, then clicking 'Load unpacked' and selecting the folder."
          " Happy coding!")
    
if __name__ == "__main__":
    main()