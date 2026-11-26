import customtkinter as ctk
from watermark_funcs import save_image, upload_image, select_logo_watermark, apply_custom_text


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


    logo_upload_button = ctk.CTkButton(
        root,
        text="Upload Watermark Logo",
        width=180,
        height=40,
        corner_radius=10,
        fg_color="#8B5CF6",
        hover_color="#7C3AED",
        font=ctk.CTkFont(family="Helvetica", size=14, weight="bold"),
        command=lambda: select_logo_watermark(image_label),
    )
    logo_upload_button.pack(side="bottom", padx=8)


    text_row = ctk.CTkFrame(root, fg_color="transparent")
    text_row.pack(side="bottom", pady=(15, 8))

    text_entry = ctk.CTkEntry(
        text_row,
        placeholder_text="Enter watermark text...",
        width=260,
        height=40,
        corner_radius=10,
        fg_color="#F4F4F5",
        text_color="#18181B",
        border_color="#D4D4D8",
        font=ctk.CTkFont(family="helvetica", size=14),
    )
    text_entry.pack(side="left", padx=(0, 8))

    apply_text_button = ctk.CTkButton(
        text_row,
        text="Apply Text",
        width=120,
        height=40,
        corner_radius=10,
        fg_color="#F59E0B",
        hover_color="#D97706",
        font=ctk.CTkFont(family="helvetica", size=14, weight="bold"),
        command=lambda: apply_custom_text(text_entry.get(), image_label),
    )
    apply_text_button.pack(side="left")

    return root