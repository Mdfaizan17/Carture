import tkinter as tk
from PIL import Image, ImageTk

def fade_in(image_label, images, index=0, alpha=0):
    if alpha < 1:
        image = images[index].copy()
        image.putalpha(int(255 * alpha))
        photo = ImageTk.PhotoImage(image)

        image_label.configure(image=photo)
        image_label.image = photo

        alpha += 0.025
        image_label.after(10, fade_in, image_label, images, index, alpha)
    else:
        index = (index + 1) % len(images)
        image_label.after(1000, fade_out, image_label, images, index)

def fade_out(image_label, images, index, alpha=1):
    if alpha > 0:
        image = images[index].copy()
        image.putalpha(int(255 * alpha))
        photo = ImageTk.PhotoImage(image)

        image_label.configure(image=photo)
        image_label.image = photo

        alpha -= 0.025
        image_label.after(10, fade_out, image_label, images, index, alpha)
    else:
        image_label.after(1000, fade_in, image_label, images, index)

# Example usage
root = tk.Tk()

# Load your images here
image_paths = ['image.png',"img.jpg",'lp.png','1.png']

images = [Image.open(path).convert("RGBA") for path in image_paths]

image_label = tk.Label(root)
image_label.pack()

fade_in(image_label, images)

root.mainloop()
