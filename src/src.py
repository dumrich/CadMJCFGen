import tkinter as tk
from tkinter import ttk, messagebox
import json
import subprocess
import os

def export_to_mujoco():
    doc_id = entry.get().strip()
    if not doc_id:
        messagebox.showerror("Error", "Please enter a Document ID")
        return

    export_btn.config(state="disabled", text="Exporting...")
    root.update()

    config = {"documentId": doc_id, "output_format": "mujoco"}

    try:
        with open("config.json", "w") as f:
            json.dump(config, f, indent=2)

        result = subprocess.run(["onshape-to-robot", "config.json"],
                              capture_output=True, text=True)

        if result.returncode == 0:
            messagebox.showinfo("Success", "Export completed successfully!")
        else:
            messagebox.showerror("Error", f"Export failed:\n{result.stderr}")

    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

    finally:
        export_btn.config(state="normal", text="Export to MuJoCo")

root = tk.Tk()
root.title("Onshape to MuJoCo Exporter")
root.geometry("500x300")
root.configure(bg="#f0f0f0")
root.resizable(False, False)

frame = tk.Frame(root, bg="#f0f0f0", padx=30, pady=30)
frame.pack(expand=True, fill="both")

title_label = tk.Label(frame, text="🤖 Onshape to MuJoCo Exporter",
                       font=("Helvetica", 18, "bold"), bg="#f0f0f0", fg="#2c3e50")
title_label.pack(pady=(0, 30))

input_frame = tk.Frame(frame, bg="#f0f0f0")
input_frame.pack(pady=(0, 20), fill="x")

tk.Label(input_frame, text="Document ID:", font=("Helvetica", 12),
         bg="#f0f0f0", fg="#34495e").pack(anchor="w", pady=(0, 5))

entry = tk.Entry(input_frame, width=50, font=("Helvetica", 11), relief="solid",
                 bd=1, highlightthickness=2, highlightcolor="#3498db")
entry.pack(fill="x", ipady=8)

export_btn = tk.Button(frame, text="Export to MuJoCo", command=export_to_mujoco,
                       bg="#3498db", fg="black", font=("Helvetica", 12, "bold"),
                       relief="flat", padx=30, pady=12, cursor="hand2",
                       activebackground="#2980b9", activeforeground="black")
export_btn.pack(pady=(30, 0))

info_label = tk.Label(frame, text="Enter your Onshape document ID above and click export",
                      font=("Helvetica", 10), bg="#f0f0f0", fg="#7f8c8d")
info_label.pack(pady=(20, 0))

root.mainloop()