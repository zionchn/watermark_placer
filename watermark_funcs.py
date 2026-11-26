import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageDraw, ImageFont

# Stores the full res image for download later
final_image = None


# Upload image function with PIL library
def upload_image(image_label: ctk.CTkLabel):
    global final_image
    # This code opens the file dialog
    file_path = filedialog.askopenfilename(title="Select an image",
                                           filetypes=[("Image Files", "*.png *.jpg *.jpeg *.gif *.bmp")])
    
    if file_path:
        original_img = Image.open(file_path)
        final_image = add_text_watermark(original_img, text="Zion Chukwunelo")
        
        preview_image = final_image.copy()
        preview_image.thumbnail((400, 400))

        # converts photo to make it tkinter compatible
        photo = ctk.CTkImage(
            light_image=preview_image,
            dark_image=preview_image,
            size=preview_image.size
        )

        image_label.configure(image=photo, text="")
        image_label.image = photo


# Add watermark function
def add_text_watermark(image, text="Zion Chukwunelo", opacity=170):
    base = image.convert("RGBA")

    txt_layer = Image.new("RGBA", base.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(txt_layer)

    font_size = max(16, int(base.width * 0.05))
    try:
        font = ImageFont.truetype("Arial.tff", font_size)
    except IOError:
        font = ImageFont.load_default()

    # Position it in the bottom right corner
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    margin = int(base.width * 0.03)
    x = base.width - text_width - margin
    y = base.height - text_height - margin

    draw.text((x, y), text, fill=(255, 255, 255, opacity), font=font)

    # This merges the watermark onto the image
    watermarked = Image.alpha_composite(base, txt_layer)
    return watermarked


# save image function
def save_image():
    if final_image is None:
        messagebox.showwarning("No Image", "Please upload an image first")
        return
    
    # this opens the save as dialog on your computer
    save_path = filedialog.asksaveasfilename(title="Save Watermarked Image",
                                             defaultextension=".png",
                                             filetypes=[
                                                 ("PNG file", "*.png"),
                                                 ("JPEG file", "*.jpg")
                                             ])
    
    if save_path:
        # Jpegs don't support transparent RGBs for some reason, so i'm converting them
        if save_path.lower().endswith((".jpg", ".jpeg")):
            final_image.convert("RGB").save(save_path, quality=95)
        else:
            final_image.save(save_path)

        messagebox.showinfo("Saved", "Image Downloaded Successfully!")