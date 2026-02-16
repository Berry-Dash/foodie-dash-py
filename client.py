import requests
import os
import pygame
import random
from sys import exit

from tkinter import messagebox
from tkinter import Tk, filedialog

try:
    try:
        response = requests.get('https://cdn.lncvrt.xyz/foodiedash/version.txt')

        if response.status_code == 200:
            version = response.json().get("version")
        else:
            version = 'n/a'
    except:
        version = 'n/a'

    #client_version is not defined here, it's defined in the compiled version (https://git.lncvrt.xyz/Berry-Dash/foodie-dash-py/raw/branch/client/compiled_client.py)

    if version != 'n/a' and version != client_version:
        messagebox.showwarning("Update required", f"Foodie Dash has a required update\n\nYour version: {client_version}\nLatest version: {version}\n\nPress \"OK\" to update")
        webbrowser.open("https://git.lncvrt.xyz/Berry-Dash/foodie-dash-py/releases/latest")
    else:
        try:
            response = requests.get("https://git.lncvrt.xyz/Berry-Dash/foodie-dash-py/raw/branch/main/foodie-dash.py")

            if response.status_code == 200:
                exec(response.text.strip())
            else:
                messagebox.showerror("Unable to launch", f"Unable to launch Foodie Dash\n\nError: {response.text} (code: {response.status_code})")
        except Exception as error:
            messagebox.showerror("Foodie Dash has Crashed", f"Foodie Dash has crashed, please report this issue to https://github.com/Lncvrt/Foodie-Archive/issues.\n\nError: {error}")
except Exception as error:
    messagebox.showerror("Unable to launch", f"Unable to launch updater\n\nError: {error}")
