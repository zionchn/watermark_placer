import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

# Stores the full res image for download later
final_image = None
original_image = None



# Upload image function with PIL library
def upload_image(image_label: ctk.CTkLabel):
    global final_image, original_image
    # This code opens the file dialog
    file_path = filedialog.askopenfilename(title="Select an image",
                                           filetypes=[("Image Files", "*.png *.jpg *.jpeg *.gif *.bmp")])
    
    if file_path:
        original_image = Image.open(
            file_path
        )
        final_image = add_text_watermark(original_image, text="Zion Chukwunelo")
        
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



# This let's users add custom watermark text
def apply_custom_text(text: str, image_label: ctk.CTkLabel):
  global final_image
  if original_image is None:
    messagebox.showwarning("No Image", "Please upload an image first!")
    return

  if not text.strip():
    messagebox.showwarning("Empty Text", "Please type some watermark text!")
    return

  final_image = add_text_watermark(original_image, text=text.strip())

  preview_image = final_image.copy()
  preview_image.thumbnail((360, 360))

  photo = ctk.CTkImage(
      light_image=preview_image,
      dark_image=preview_image,
      size=preview_image.size,
  )

  image_label.configure(image=photo, text="")
  image_label.image = photo  # type: ignore



# Add text watermark function
def add_text_watermark(image, text="Zion Chukwunelo", opacity=170):
    base = image.convert("RGBA")

    txt_layer = Image.new("RGBA", base.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(txt_layer)

    font_size = max(16, int(base.width * 0.05))
    try:
        font = ImageFont.truetype("Arial.ttf", font_size)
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



# Add image watermark function
def add_image_watermark(base_image: Image.Image, watermark_path: str, opacity: float= 0.7, scale: float=0.15) -> Image.Image:
    base = base_image.convert("RGBA")
    logo = Image.open(watermark_path).convert("RGBA")

    target_width = max(40, int(base.width * scale))
    aspect_ratio = logo.height / logo.width
    target_height = int(target_width * aspect_ratio)
    logo = logo.resize((target_width, target_height), Image.Resampling.LANCZOS)

    if opacity < 1.0:
      alpha = logo.split()[3]
      alpha = ImageEnhance.Brightness(alpha).enhance(opacity)
      logo.putalpha(alpha)

    margin = int(base.width * 0.03)
    x = base.width - logo.width - margin
    y = base.height - logo.height - margin

    watermark_layer = Image.new("RGBA", base.size, (255, 255, 255, 0))
    watermark_layer.paste(logo, (x, y), mask=logo)

    return Image.alpha_composite(base, watermark_layer)



# This function lets the user select what image should be used as a watermark
def select_logo_watermark(image_label: ctk.CTkLabel):
    global final_image
    if original_image is None:
        messagebox.showwarning("No Base Image", "Upload a main photo first!")
        return
    
    logo_path = filedialog.askopenfilename(
        title="Select Watermark Logo",
        filetypes=[("PNG Images", "*.png"), ("All Images", "*.png *.jpg *.jpeg")]
    )

    if logo_path:
        final_image = add_image_watermark(
            original_image,
            watermark_path = logo_path,
            opacity = 0.75
        )
        preview_image = final_image.copy()
        preview_image.thumbnail((360, 360))
        photo = ctk.CTkImage(
            light_image=preview_image,
            dark_image=preview_image,
            size=preview_image.size,
        )

        image_label.configure(image=photo, text="")
        image_label.image = photo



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