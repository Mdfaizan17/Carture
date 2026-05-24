# def profile_photo(parent,user_name_text):
# 	def fetch_image(url):
# 	    with urlopen(url) as response:
# 	        image_data = response.read()
# 	    return image_data

# 	def display_rounded_image(url):
# 	    image_data = fetch_image(url)
# 	    image = Image.open(io.BytesIO(image_data))


# 	    image = image.resize((size_photo, size_photo))
	    
# 	    # Create a rounded mask
# 	    mask = Image.new("L", (size_photo, size_photo), 0)
# 	    draw = ImageDraw.Draw(mask)
# 	    draw.ellipse((0, 0, size_photo, size_photo), fill=255)
# 	    # Apply the mask to the image
# 	    image.putalpha(mask)
# 	    photo = ImageTk.PhotoImage(image)
# 	    user_dp_label = Label(parent, bg=navbar_background,image=photo)
# 	    user_dp_label.image = photo
# 	    user_name_label=customtkinter.CTkLabel(parent,text=user_name_text,text_color='white',font=user_name_font,)

# 	    def pack_if_not_packed(widget):
# 	    	global is_userimage_packed
# 	    	if not is_userimage_packed:
# 	    		widget.pack(pady=30,padx=5,side='left',anchor=tkinter.NW)
# 	    		user_name_label.pack(pady=30,padx=10,side='left',anchor=tkinter.NW)
# 	    		is_userimage_packed = True
	    	
# 	    def repack_button():
# 	    	pack_if_not_packed(user_dp_label)
# 	    repack_button()

# 	url = 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTVmgNQmejymCpB-cWY_aYJlJD5j1sKFZgSdQ&s'  
# 	display_rounded_image(url)



import tkinter as tk
from PIL import Image, ImageTk

def fade_in(image_label, images, index=0, alpha=0):
    if alpha < 1:
        image = images[index].copy()
        image.putalpha(int(255 * alpha))
        photo = ImageTk.PhotoImage(image)

        image_label.configure(image=photo)
        image_label.image = photo

        alpha += 0.03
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

        alpha -= 0.03
        image_label.after(10, fade_out, image_label, images, index, alpha)
    else:
        image_label.after(1000, fade_in, image_label, images, index)

# Example usage
root = tk.Tk()

# Load your images here
image_paths = ['image.png',"img.jpg",'lp.png']

images = [Image.open(path).convert("RGBA") for path in image_paths]

image_label = tk.Label(root)
image_label.pack()

fade_in(image_label, images)

root.mainloop()
