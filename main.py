import random
import string
from pathlib import Path
from tkinter import messagebox

import customtkinter as ctk
from PIL import Image, UnidentifiedImageError

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Hospital Login")
app.geometry("1080x700")
app.resizable(False, False)

BASE_DIR = Path(__file__).resolve().parent

login_frame = None
new_patient_frame = None



def load_ctk_image(relative_path, size):
    path = BASE_DIR / relative_path
    if not path.exists():
        return None
    

    try:
        image = Image.open(path)
        return ctk.CTkImage(light_image=image, size=size)
    except (UnidentifiedImageError, OSError):
        return None

    

def create_input_row(parent, icon_path, placeholder, variable, width=320, password=False):
    input_frame = ctk.CTkFrame(parent, height=48, width=500, fg_color="#2A2D2E", corner_radius=12)
    input_frame.pack(pady=10, ipadx=8, ipady=4)
    input_frame.pack_propagate(False)

    icon = load_ctk_image(icon_path, (24, 24))
    icon_label = ctk.CTkLabel(input_frame, text="", image=icon, fg_color="transparent")
    icon_label.pack(side="left", padx=(12, 6))

    entry = ctk.CTkEntry(
        input_frame,
        textvariable=variable,
        placeholder_text=placeholder,
        font=("Segoe UI", 15),
        height=32,
        width=width,
        text_color="#f3f3f3",
        fg_color="transparent",
        border_width=0,
        show="*" if password else None,
    )
    entry.pack(side="left", fill="both", expand=True, padx=(0, 12))
    return entry


def show_frame(frame):
    for other in (login_frame, new_patient_frame):
        if other is not None and other is not frame:
            other.pack_forget()
    frame.pack(fill="both", expand=True)


def validate_login(username, uid, status_label):
    if not username.strip() or not uid.strip():
        status_label.configure(text="Please enter both your username and UID.", text_color="#ff6b6b")
        return

    status_label.configure(text=f"Welcome {username}! Login simulated successfully.", text_color="#4caf50")
    messagebox.showinfo("Login", f"Welcome {username}.")


def clear_fields(*fields):
    for field in fields:
        field.delete(0, "end")


def generate_uid(name_var, symptoms_var, address_var, status_label):
    name = name_var.get().strip()
    symptoms = symptoms_var.get().strip()
    address = address_var.get().strip()

    if not name or not symptoms or not address:
        status_label.configure(text="Please complete all registration fields.", text_color="#ff6b6b")
        return

    uid = "".join(random.choices(string.ascii_uppercase + string.digits, k=8))
    status_label.configure(text=f"Generated UID for {name}: {uid}", text_color="#4caf50")
    messagebox.showinfo("Registration", f"UID generated: {uid}")


def Login_Page():
    global login_frame
    login_frame = ctk.CTkFrame(app, fg_color="transparent")

    bg_image = load_ctk_image("images/bg.jpg", (1080, 700))

    background = ctk.CTkLabel(
        app,
        text="",
        image=bg_image
    )

    background.place(x=0, y=0, relwidth=1, relheight=1)
    background.lower()   # Send background behind everything

    form_frame = ctk.CTkFrame(
        login_frame,
        width=560,
        height=520,
        corner_radius=24,
        fg_color="#1F2226",
        border_width=1,
        border_color="#5E5E5E",
    )
    form_frame.pack(padx=60, pady=50)
    form_frame.pack_propagate(False)

    logo_image = load_ctk_image("images/logohcv.png", (74, 64))
    hospital_label = ctk.CTkLabel(
        form_frame,
        text="Dugessi Hospital",
        image=logo_image,
        compound="left",
        font=("Segoe UI", 32, "bold"),
    )
    hospital_label.pack(pady=(40, 20))

    username_var = ctk.StringVar(value="")
    uid_var = ctk.StringVar(value="")
    status_label = ctk.CTkLabel(form_frame, text="", font=("Segoe UI", 12), text_color="#ffffff")
    status_label.pack(pady=(8, 0))

    create_input_row(form_frame, "images/logo_2.png", "Email or username", username_var)
    create_input_row(form_frame, "images/taala.png", "UID", uid_var, password=True)

    button_row = ctk.CTkFrame(form_frame, fg_color="transparent")
    button_row.pack(pady=20)

    ctk.CTkButton(
        button_row,
        text="Login",
        font=("Segoe UI", 16, "bold"),
        width=180,
        image=load_ctk_image("images/locking.webp", (20, 20)),
        height=40,
        corner_radius=10,
        fg_color="#1E90FF",
        hover_color="#1C86EE",
        command=lambda: validate_login(username_var.get(), uid_var.get(), status_label),
    ).pack(side="left", padx=8)

    ctk.CTkButton(
        button_row,
        text="New Patient",
        font=("Segoe UI", 16, "bold"),
        width=180,
        image=load_ctk_image("images/plus.webp", (20, 20)),
        height=40,
        corner_radius=10,
        fg_color="#32CD32",
        hover_color="#2E8B57",
        command=lambda: show_frame(new_patient_frame),
    ).pack(side="left", padx=8)

    return login_frame


def New_Patient_Page():
    global new_patient_frame
    new_patient_frame = ctk.CTkFrame(app, fg_color="transparent")

    form_frame = ctk.CTkFrame(
        new_patient_frame,
        width=620,
        height=560,
        corner_radius=24,
        fg_color="#1F2226",
        border_width=1,
        border_color="#5E5E5E",
    )
    form_frame.pack(padx=60, pady=40)
    form_frame.pack_propagate(False)

    title_label = ctk.CTkLabel(
        form_frame,
        text="New Patient Registration",
        font=("Segoe UI", 28, "bold"),
    )
    title_label.pack(pady=(40, 20))

    name_var = ctk.StringVar(value="")
    symptoms_var = ctk.StringVar(value="")
    address_var = ctk.StringVar(value="")
    status_label = ctk.CTkLabel(form_frame, text="", font=("Segoe UI", 12), text_color="#ffffff")
    status_label.pack(pady=(5, 0))

    name_entry = create_input_row(form_frame, "images/logo.png", "Name", name_var)
    symptoms_entry = create_input_row(form_frame, "images/logo_2.png", "Symptoms", symptoms_var)
    address_entry = create_input_row(form_frame, "images/taala.png", "Address", address_var)

    button_row = ctk.CTkFrame(form_frame, fg_color="transparent")
    button_row.pack(pady=20)

    ctk.CTkButton(
        button_row,
        text="Generate UID",
        font=("Segoe UI", 15, "bold"),
        width=180,
        height=40,
        corner_radius=10,
        fg_color="#1E90FF",
        hover_color="#1C86EE",
        command=lambda: generate_uid(name_var, symptoms_var, address_var, status_label),
    ).pack(side="left", padx=8)

    ctk.CTkButton(
        button_row,
        text="Clear",
        font=("Segoe UI", 15, "bold"),
        width=180,
        height=40,
        corner_radius=10,
        fg_color="#FF4500",
        hover_color="#CD3700",
        command=lambda: clear_fields(name_entry, symptoms_entry, address_entry),
    ).pack(side="left", padx=8)

    ctk.CTkButton(
        form_frame,
        text="Back to Login",
        font=("Segoe UI", 13, "bold"),
        width=180,
        height=36,
        corner_radius=10,
        fg_color="#6c757d",
        hover_color="#5a6268",
        command=lambda: show_frame(login_frame),
    ).pack(pady=10)

    return new_patient_frame


if __name__ == "__main__":
    login_frame = Login_Page()
    new_patient_frame = New_Patient_Page()

    icon_path = BASE_DIR / "images" / "logo.ico"
    if icon_path.exists():
        app.iconbitmap(str(icon_path))

    show_frame(login_frame)
    app.mainloop()
    #made the Generate uid function yeeeeah!