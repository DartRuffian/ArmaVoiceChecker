import os
import tkinter as tk
from tkinter import filedialog


def walk_voice_dir(root_dir):
    """Walks over a given voice directory and returns relative paths (from the protocol folder) to all ogg files"""
    output = []
    for root, _, files in os.walk(root_dir):
        for file in files:
            # We don't care about the voice name / protocol, so delete them
            # [2:] to remove leading ".\"
            base_dir = root[2:].split("\\")
            del base_dir[0:2]
            if (not base_dir):
                continue
            base_dir = "\\".join(base_dir)

            # We only care about the oggs, the .lip files will be checked after
            if (not file.endswith(".ogg")):
                continue
            output.append(f"{base_dir}\\{file}\n")

    return output


def get_vanilla_files():
    output = walk_voice_dir(r"Male01ENG")
    if (output):
        with open("voice_files.txt", "w") as f:
            f.writelines(output)


class App:
    def __init__(self, root):
        self.root = root
        self.voice_dir = ""
        self.main_menu()

    def btn_get_voice_dir(self):
        self.voice_dir = filedialog.askdirectory()
        self.voice_dir_edit.insert(0, self.voice_dir)

    def main_menu(self):
        tk.Label(text="Voice Directory").grid(row=0, column=0)
        tk.Label(text="Select the protocol folder (e.g. RadioProtocolENG)").grid(
            row=1, column=0)
        self.voice_dir_edit = tk.Entry()
        self.voice_dir_edit.grid(row=2, column=0, columnspan=5, padx=10)
        self.voice_dir_edit.bind("<Return>", self.validate_files)

        voice_dir_button = tk.Button(
            text="Select Folder", command=self.btn_get_voice_dir)
        voice_dir_button.grid(row=2, column=5)

        tk.Button(text="Validate", command=self.validate_files).grid(
            row=3, column=0)

        self.result_label = tk.Label(text="")
        self.result_label.grid(row=4, column=0)

    def validate_files(self):
        if (not os.path.isfile("./voice_files.txt")):
            get_vanilla_files()
        # self.result_label["text"] = "Ok"

        with open("./voice_files.txt", "r") as f:
            vanilla_files = f.readlines()

        if (not vanilla_files):
            self.result_label["text"] = "Voice line data missing"
            self.result_label["fg"] = "#FF0000"

        path = self.voice_dir_edit.get()
        voice_files = walk_voice_dir(path)

        missing_files = []
        for i in voice_files:
            if (not i in vanilla_files):
                missing_files.append(i)

        if (missing_files):
            with open("missing_voice_files.txt", "w") as f:
                f.writelines(missing_files)
            self.result_label["text"] = f"Missing {len(missing_files)}/{len(vanilla_files)} voice files!"
            self.result_label["fg"] = "#FF0000"
