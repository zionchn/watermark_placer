import customtkinter as ctk
from watermark_funcs import save_image, upload_image


def create_app():

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    root = ctk.CTk()
    root.title("Watermark Placer")
    root.minsize(740, 760)
    root.configure(fg_color="white")


    # header title
    title_label = ctk.CTkLabel(
        root,
        text="Welcome to my Watermark Placer",
        font=ctk.CTkFont(family="helvetica", size=20, weight="bold"),
        text_color="#1b1b1b"
    )
    title_label.pack(side="top", pady=(20, 5))


    upload_button = ctk.CTkButton(
        root,
        text="Upload Image",
        width=220,
        height=40,
        corner_radius=10,
        fg_color="#3B82F6",
        hover_color="#2563EB",
        font=ctk.CTkFont(family="helvetica", size=14, weight="bold"),
        command=lambda: upload_image(image_label)
    )    
    upload_button.pack(side="top", pady=20)


    preview_card = ctk.CTkFrame(
        root,
        fg_color="#27272A",
        border_width=2,
        border_color="#3F3F46",
        corner_radius=14
    )
    preview_card.pack(expand=True, fill="both", padx=30, pady=5)


    image_label = ctk.CTkLabel(
        preview_card,
        text='No image selected.\nClick "Upload Image" to preview',
        text_color="#A1A1AA",
        font=ctk.CTkFont(family="helvetica", size=14))
    image_label.pack(expand=True, fill="both", padx=12, pady=12)

    saveimg_button = ctk.CTkButton(
        root,
        text="Save Image",
        width=220,
        height=40,
        corner_radius=10,
        fg_color="#10B981",
        hover_color="#059669",
        font=ctk.CTkFont(family="helvetica", size=14, weight="bold"),
        command=save_image)
    saveimg_button.pack(side="bottom", pady=(15, 25))

    return root