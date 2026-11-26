import tkinter as tk
from watermark_funcs import upload_image, save_image
from ui import create_app


# Main components are in the ui.py and the watermark_funcs.py


if __name__ == "__main__":
    app = create_app()
    app.mainloop()
