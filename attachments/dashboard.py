import customtkinter
import tkinter
from tkinter import *
from PIL import ImageTk,Image, ImageDraw, ImageOps,ImageFont
import io
from urllib.request import urlopen



#COLOR_CODES
navbar_background="#000000"
navbar_highlighted_colour="#904E00"
neutral_color="#FFFFFF"
Search_box_color="#000A61"


user_name_font=('Georgia',17)
button_font=('Calibri',17)



size_photo=90
is_userimage_packed=False

def profile_photo(parent,user_name_text):
	def fetch_image(url):
	    with urlopen(url) as response:
	        image_data = response.read()
	    return image_data

	def display_rounded_image(url):
	    image_data = fetch_image(url)
	    image = Image.open(io.BytesIO(image_data))


	    image = image.resize((size_photo, size_photo))
	    
	    # Create a rounded mask
	    mask = Image.new("L", (size_photo, size_photo), 0)
	    draw = ImageDraw.Draw(mask)
	    draw.ellipse((0, 0, size_photo, size_photo), fill=255)
	    # Apply the mask to the image
	    image.putalpha(mask)
	    photo = ImageTk.PhotoImage(image)
	    user_dp_label = Label(parent, bg=navbar_background,image=photo)
	    user_dp_label.image = photo
	    user_name_label=customtkinter.CTkLabel(parent,text=user_name_text,text_color='white',font=user_name_font,)

	    def pack_if_not_packed(widget):
	    	global is_userimage_packed
	    	if not is_userimage_packed:
	    		widget.pack(pady=30,padx=5,side='left')
	    		user_name_label.pack(pady=30,padx=10,side='left')
	    		is_userimage_packed = True
	    	
	    def repack_button():
	    	pack_if_not_packed(user_dp_label)
	    repack_button()

	url = 'https://upload.wikimedia.org/wikipedia/commons/thumb/1/18/Bugatti_Chiron_1.jpg/800px-Bugatti_Chiron_1.jpg'  
	display_rounded_image(url)


MAXW=10
MAXH=10
padx=20


def dashboard_frame(parent):
	navbar=customtkinter.CTkFrame(parent,fg_color=navbar_background,corner_radius=0)
	navbar.pack(side='left',fill='y',anchor=tkinter.NW,)
	
	

	frame_for_navigations=customtkinter.CTkFrame(navbar,fg_color=navbar_background,corner_radius=0)
	frame_for_navigations.pack(fill='both',anchor=tkinter.NW,side='top',expand=True)


	dashboard_working_frame=customtkinter.CTkFrame(parent,fg_color=neutral_color,corner_radius=0)

	header_frame=customtkinter.CTkFrame(dashboard_working_frame,fg_color=neutral_color,corner_radius=25)
	header_frame.pack(fill='x',padx=30,pady=15)

		logout_btn=customtkinter.CTkButton(header_frame,text=' Logout ',font=button_font,fg_color='#d9d5d4',text_color='black',corner_radius=0)
		logout_btn.pack(anchor=tkinter.NW,side='right',padx=5,pady=5)


	frame_for_image=customtkinter.CTkFrame(dashboard_working_frame,fg_color=neutral_color,corner_radius=25)
	frame_for_image.pack(fill='x',padx=30,pady=15)
	def get_frame_size_dashboard():
		global MAXH,MAXW
		frame_for_image.update()
		frame_width = frame_for_image.winfo_width()
		frame_height = frame_for_image.winfo_height()
		MAXH=frame_height
		MAXW=frame_width
		print(MAXW)
		print(MAXH)
	
	about_working_frame=customtkinter.CTkFrame(parent,fg_color=neutral_color,corner_radius=0)

	dashboard_button=customtkinter.CTkButton(frame_for_navigations,text=' Dashboard ',font=button_font,fg_color=navbar_background,hover_color=navbar_highlighted_colour,corner_radius=0)
	dashboard_button.pack(fill='x',anchor=tkinter.NW,side='top',padx=5,pady=5)

	frame_img_path='dashboard_img.jpg'
	image=Image.open(frame_img_path)
	draw=ImageDraw.Draw(image)
	
	
	def call_dashboard_working():
		dashboard_working_frame.pack(side='left',fill='both',anchor=tkinter.NW,expand=True,)
		about_working_frame.pack_forget()
		get_frame_size_dashboard()
				
		global photo
		photo=customtkinter.CTkImage(image,size=(MAXW,MAXH),)
		set_image_label=customtkinter.CTkLabel(frame_for_image,image=photo,text=None)
		set_image_label.pack()

		def txt(txt_label,padx,bottom_left_padding,font_size):
			text = txt_label
			font = ImageFont.truetype("georgia.ttf", font_size,)
			image_width, image_height = image.size
			text_width, text_height = draw.textsize(text, font=font)
			position = (padx, image_height - text_height - bottom_left_padding)  # Aligns text to the bottom-left with padding
			draw.text(position, text, fill="white", font=font)
			updated_photo = customtkinter.CTkImage(image,size=(MAXW,MAXH),)
			set_image_label.configure(image=updated_photo)
			set_image_label.image = updated_photo
		txt("Welcome Back!",padx,padx+15,25)
		txt("Keep track of your skills!",padx+5,15,10)

	def logout():
		
		import app
		navbar.pack_forget()
		frame_for_user_details.pack_forget()
		frame_for_navigations.pack_forget()
		dashboard_working_frame.pack_forget()
		header_frame.pack_forget()
		about_working_frame.pack_forget()
		app.login_in_screen()
	logout_btn.configure(command=logout)

	dashboard_button.configure(command=call_dashboard_working)




	def call_about_working():
		about_working_frame.pack(side='left',fill='both',anchor=tkinter.NW,expand=True,)
		dashboard_working_frame.pack_forget()

	

	about_career_canvas_button=customtkinter.CTkButton(frame_for_navigations,text=' About Career Canvas ',font=button_font,fg_color=navbar_background,hover_color=navbar_highlighted_colour,corner_radius=0)
	about_career_canvas_button.pack(fill='x',anchor=tkinter.NW,side='top',padx=5,pady=5)

	about_career_canvas_button.configure(command=call_about_working)





def login(forget_me):
	forget_me.pack_forget()
