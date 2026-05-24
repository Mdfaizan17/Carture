import customtkinter
import tkinter
from tkinter import *
from PIL import ImageTk,Image, ImageDraw, ImageOps,ImageFont
import io
from urllib.request import urlopen
from CTkMessagebox import CTkMessagebox
import time
import random
import threading
from email.message import EmailMessage
import ssl
import smtplib
import requests
from bs4 import BeautifulSoup


def otp_generate():
	global otp_varialble
	otp_varialble=random.randint(100000, 999999)
	print(otp_varialble)
	return otp_varialble



app=customtkinter.CTk(fg_color='white')


app.title("Carture")
app.state("zoomed")
rounded_radius=10
overall_app_frame=customtkinter.CTkFrame(app, fg_color='white',corner_radius=rounded_radius)
overall_app_frame.pack(side='left',padx=0,fill='both',expand=True)
login_frame=customtkinter.CTkFrame(overall_app_frame, fg_color='white',corner_radius=rounded_radius)

left_photo_Frame=customtkinter.CTkFrame(login_frame, fg_color='white',corner_radius=rounded_radius)

right_frame=customtkinter.CTkFrame(login_frame, fg_color='white',corner_radius=rounded_radius)



white_color="#ffffff"
navbar_background="#000000"
navbar_highlighted_colour="#904E00"
neutral_color="#FFFFFF"
Search_box_color="#000A61"
info_text_font=('Georgia',17)
button_font=('Calibri',17)
label_font_for_heading=('Bahnschrift SemiLight SemiConde',48,'bold')
content_font=("Century Gothic",20,'bold')
background_frame_color='#bac1b9'



size_photo=90
is_userimage_packed=False


MAXH=1
MAXW=1
def get_frame_size():
	global MAXH,MAXW
	frame_width = left_photo_Frame.winfo_width()
	frame_height = left_photo_Frame.winfo_height()
	MAXH=frame_height
	MAXW=frame_width
	print(MAXW)
	
login_sep_frame=customtkinter.CTkFrame(right_frame,fg_color='white',corner_radius=rounded_radius)
mt=customtkinter.CTkLabel(login_sep_frame,text=None,font=('goergia',17,'bold'))
login_label=customtkinter.CTkLabel(login_sep_frame,text="Login",text_color='black',font=('goergia',36,'bold'))
mt1=customtkinter.CTkLabel(login_sep_frame,text=None,font=('goergia',17,'bold'))
separator=customtkinter.CTkFrame(login_sep_frame,height=5,width=50,fg_color='blue',border_color='grey',corner_radius=rounded_radius)

		

def user_details_frame():
	
	
	login_sep_frame.pack(side='top',anchor=tkinter.N,padx=10,pady=20,fill='x',)


	


	
	mt.pack(pady=50,padx=10)
	
	login_label.pack(pady=5,padx=10)
	separator.pack(padx=35,pady=0,anchor=tkinter.CENTER,)

	
	mt1.pack(pady=10,padx=10)
frame_user_name=customtkinter.CTkFrame(right_frame,fg_color='transparent')
class separators:
	def __init__(self,parent,padx_val,pady_val=0,color='blue',height=3,bd_color='grey',):
		self.separator=customtkinter.CTkFrame(parent,height=height,fg_color=color,border_color=bd_color)
		self.separator.pack(padx=padx_val,pady=pady_val,fill='x',)
	def dont_pack(self):
		self.separator.pack_forget()

MAXW=10
MAXH=10
padx=20
user_name=customtkinter.CTkEntry(right_frame,border_width=1.2,fg_color='transparent',border_color='grey',font=('calibri',17,),height=35,corner_radius=rounded_radius)
user_otp=customtkinter.CTkEntry(right_frame,border_width=1.2,fg_color='transparent',border_color='grey',font=('calibri',17,),height=35,corner_radius=rounded_radius)
button_frame=customtkinter.CTkFrame(right_frame,fg_color='transparent')
send_otp_button=customtkinter.CTkButton(button_frame,hover_color='black',text='Send OTP',fg_color='blue',text_color='white',height=35,corner_radius=rounded_radius,font=('calibri',17,),)
login_button=customtkinter.CTkButton(button_frame,hover_color='black',text='Login',fg_color='blue',text_color='white',height=35,corner_radius=rounded_radius,font=('calibri',17,),)
login_without_otp=customtkinter.CTkButton(button_frame,hover=False,text='Login without OTP',fg_color='transparent',text_color='red',height=35,corner_radius=rounded_radius,font=('calibri',17,),)
user_name_label=customtkinter.CTkLabel(frame_user_name,text='Email*',text_color='grey',fg_color='transparent',height=35,corner_radius=rounded_radius)
frame_user_otp=customtkinter.CTkFrame(right_frame,fg_color='transparent')
otp_label=customtkinter.CTkLabel(frame_user_otp,text='OTP',text_color='grey',fg_color='transparent',height=35,corner_radius=rounded_radius)
label = Label(left_photo_Frame, bg='white')
def pack_forget_rg_w():
	login_sep_frame.pack_forget()
	label.pack_forget()
	mt.pack_forget()
	login_label.pack_forget()
	separator.pack_forget()
	mt1.pack_forget()
	frame_user_name.pack_forget()
	user_name_label.pack_forget()
	user_name.pack_forget()
	frame_user_otp.pack_forget()
	otp_label.pack_forget()
	user_otp.pack_forget()
	button_frame.pack_forget()
	send_otp_button.pack_forget()
	login_button.pack_forget()
	login_without_otp.pack_forget()
def pack_rg_w():
	
	frame_user_name.pack(fill='x',)

	
	user_name_label.pack(pady=0,padx=20,fill='x',side='left')
	
	user_name.pack(pady=0,padx=20,fill='x',)
	
	frame_user_otp.pack(fill='x',)
	
	
	otp_label.pack(pady=0,padx=20,fill='x',side='left')

	
	user_otp.pack(pady=0,padx=20,fill='x',)
	
	button_frame.pack(fill='x')
	
	send_otp_button.pack(pady=10,padx=20,fill='x')
	
	login_button.pack(pady=0,padx=20,fill='x')
	login_without_otp.pack(pady=0,padx=20,fill='x')
	login_button.configure(command=logged_in)
	login_without_otp.configure(command=logged_in_without_otp)





def send_otp_gmail():
    global otp_varialble
    otp_for_email=otp_generate()
    
    if len(user_name.get())<2 or "@" not in user_name.get() or '.' not in user_name.get():
        CTkMessagebox(title="Enter Email!", message="Please enter your Email Address",
              icon="warning", option_1="Retry", )
    
    else:
        try:
            email_sender='devbot.team@gmail.com'
            email_passw='qqcsuxvcapbnxwbs'
            email_receiver=user_name.get().lower().replace('\n','').replace(' ','')
            print(email_receiver)
            subject='Your Carture App Login One-Time Password (OTP)'
            body=f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Your Carture App Login One-Time Password (OTP)</title>
    </head>
    <body>
        <p><strong>Dear Carture User,</strong></p>

        <p>Welcome to <strong>Carture</strong>! As part of our secure login process, here is your One-Time Password (OTP) for logging in:</p>

        <p><strong>Your OTP: {otp_for_email}</strong></p>

        <p>Please enter the OTP on the login screen of the <strong>Carture</strong> app to complete the login process.</p>

        <p><strong>Security Reminder:</strong> To ensure the safety of your account, please refrain from sharing this OTP with anyone else.</p>

        <p>If you encounter any issues during login or have any questions, don't hesitate to contact our support team.</p>

        <p><strong>Welcome to Carture Community,</strong><br>
        <strong>Carture admin team</strong></p>
    </body>
    </html>
        """
            em=EmailMessage()
            em['From']='Carture Team'
            em['To']=email_receiver
            em['subject']=subject
            em.set_content(body,subtype='html')
            context=ssl.create_default_context()
            with smtplib.SMTP_SSL( 'smtp.gmail.com' , 465, context=context) as smtp:
                smtp.login(email_sender, email_passw)
                check_can_sending=smtp.sendmail(email_sender, email_receiver, em.as_string())

            send_otp_button.configure(state='disabled')
            
            app.after(3000,lambda:login_without_otp.pack(pady=10,padx=20,fill='x'))
            app.after(120000, lambda: send_otp_button.configure(state='normal'))
            CTkMessagebox(title="OTP!", message="Your One-Time Password (OTP) has been dispatched to your email.Please check INBOX,SPAM",
                  icon="check", option_1="Ok", )
        except (Exception,smtplib.SMTPException) as error_while_sending_otp:
            erorr_netowrk=error_while_sending_otp

            if "getaddrinfo failed" in str(erorr_netowrk):
                CTkMessagebox(title="Network Error!", message="Check your internet connection and try again.",
                  icon="warning", option_1="Retry", )
            elif  'cannot decode response' in str(error_while_sending_otp).lower() or  f'The recipient address <{user_name.get()}> is not a valid' in str(error_while_sending_otp).lower():
                CTkMessagebox(title="Error", message="Oops! An unexpected error occurred. Our team is investigating. Please try again later or continue without login. Thank you for your understanding!",
                  icon="warning", option_1="Retry", )
            else:
                print(error_while_sending_otp,'true')
                CTkMessagebox(title="Oops! Something Went Wrong", message="Oops! An unexpected error occurred. Our team is investigating. Please try again later or continure without login. Thank you for your understanding!",
                  icon="warning", option_1="Retry", )

def otp_without_freezing():
    threading.Thread(target=send_otp_gmail).start()

send_otp_button.configure(command=otp_without_freezing)






from tkvideo import tkvideo

slide_images = ["slide1.png", "slide2.png", "slide3.png"]
is_play=True
def place_image():
	app.update()
	get_frame_size()
	ff=Label(left_photo_Frame,text=None, relief='flat', )
	if is_play==True:
		player = tkvideo(r"video.mp4", ff, loop=1,size=(MAXW,MAXH)) # loops infinitely
		player.play()
		ff.place(x=0,y=0)

	else:
		del ff 




def login_in_screen():
	

	login_frame.pack(side='left',padx=10,fill='both',expand=True)
	label.pack(fill='both', expand=True, side='left', anchor=tkinter.W)
	left_photo_Frame.pack(side='left',padx=0,fill='both',expand=True)
	right_frame.pack(side='left',fill='both',ipadx=150,padx=20,)
	user_details_frame()
	pack_rg_w()
	place_image()

logged_in_main_frame=customtkinter.CTkFrame(overall_app_frame, fg_color=background_frame_color,corner_radius=rounded_radius)

# loggedin resources
def logged_in():
	global otp_varialble
	global is_play
	is_play=False
	# user_otp
	if str(user_otp.get()) !=str(otp_varialble):
		CTkMessagebox(title="OTP Error!", message="Knock-knock! Who's there? Our enchanting bots, longing for the right OTP to welcome you into their world of wonders! ",
            icon="warning", option_1="Retry", )
	else:
		

		login_frame.pack_forget()
		left_photo_Frame.pack_forget()
		right_frame.pack_forget()
		logged_in_main_frame.pack(side='left',fill='both',expand=True)
		pack_forget_rg_w()
		dashboard_frame_pack()
		
def logged_in_without_otp():
	global is_play
	is_play=False
	login_frame.pack_forget()
	left_photo_Frame.pack_forget()
	right_frame.pack_forget()
	logged_in_main_frame.pack(side='left',fill='both',expand=True)
	dashboard_frame_pack()



navbar_frame=customtkinter.CTkFrame(logged_in_main_frame, fg_color=navbar_background,corner_radius=0)
navbar_frame.pack(side='left',fill='y',anchor=tkinter.NW,)


frame_for_logo_in_navbar=customtkinter.CTkFrame(navbar_frame, fg_color=navbar_background,corner_radius=0)
frame_for_logo_in_navbar.pack(side='top',fill='x',anchor=tkinter.NW,)

is_logo_packed=False
logo_width_height=150
def navbar_logo():

    def image_data_fetch(logo_url):
        with urlopen(logo_url) as response:
            image_data = response.read()
        return image_data

    def pack_if_not_packed(widget):
        global is_logo_packed
        if not is_logo_packed:
            widget.pack(pady=20, padx=30)
            is_logo_packed = True

    def display_logo(logo_url):
        image_data = image_data_fetch(logo_url)
        image = Image.open(io.BytesIO(image_data))
        image = image.resize((logo_width_height, logo_width_height))

        mask = Image.new("L", (logo_width_height, logo_width_height), 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, logo_width_height, logo_width_height), fill=255)

        image.putalpha(mask)

        photo = ImageTk.PhotoImage(image)
        logo_at_navbar = Label(frame_for_logo_in_navbar, bg=navbar_background, image=photo)
        logo_at_navbar.image = photo
        pack_if_not_packed(logo_at_navbar)

    logo_url = "https://i.ibb.co/GMNDWyF/sendto.png"
    display_logo(logo_url)


buttons_frame_fro_navbar=customtkinter.CTkFrame(navbar_frame, fg_color=navbar_background,corner_radius=0)
buttons_frame_fro_navbar.pack(fill='both',pady=10,expand=True,anchor=tkinter.NW,side='top')

icon_H_size=10
icon_W_size=10


dashbord_button=customtkinter.CTkButton(buttons_frame_fro_navbar,hover_color=navbar_highlighted_colour,anchor='w',text='Dashboard',fg_color=navbar_background,text_color='white',height=35,corner_radius=0,font=('calibri',17,),)
dashbord_button.pack(fill='x',pady=5,padx=10,side='top',anchor=tkinter.NW,)
#icons_dalbe

photo_dash = customtkinter.CTkImage(dark_image=Image.open("dashboard_icon.png"))
dashbord_button.configure(image=photo_dash)


about_applicatoin=customtkinter.CTkButton(buttons_frame_fro_navbar,anchor='w',text='About Carture',hover_color=navbar_highlighted_colour,fg_color=navbar_background,text_color='white',height=35,corner_radius=0,font=('calibri',17,),)
about_applicatoin.pack(fill='x',pady=5,padx=10,side='top',anchor=tkinter.NW,)

logout_btn=customtkinter.CTkButton(buttons_frame_fro_navbar,text='Logout',hover_color=navbar_highlighted_colour,font=button_font,fg_color=navbar_background,text_color='white',height=35,corner_radius=0,)
logout_btn.pack(fill='x',pady=5,padx=10,side='bottom',anchor=tkinter.S,)



menu_text=customtkinter.CTkLabel(buttons_frame_fro_navbar,text='Menu',font=button_font,fg_color=navbar_background,text_color='white',height=35,corner_radius=0,)
menu_text.pack(pady=5,padx=10,side='top',anchor=tkinter.W,)


photo_about_carture=customtkinter.CTkImage(Image.open("about_icon.png"))
about_applicatoin.configure(image=photo_about_carture)



all_courses=customtkinter.CTkButton(buttons_frame_fro_navbar,anchor='w',text='Courses',hover_color=navbar_highlighted_colour,fg_color=navbar_background,text_color='white',height=35,corner_radius=0,font=('calibri',17,),)
all_courses.pack(fill='x',pady=5,padx=10,side='top',anchor=tkinter.NW,)

photo_all_courses= customtkinter.CTkImage(dark_image=Image.open("courses_icon.png"))
all_courses.configure(image=photo_all_courses)


find_jobs=customtkinter.CTkButton(buttons_frame_fro_navbar,anchor='w',text='Find Jobs',hover_color=navbar_highlighted_colour,fg_color=navbar_background,text_color='white',height=35,corner_radius=0,font=('calibri',17,),)
find_jobs.pack(fill='x',pady=5,padx=10,side='top',anchor=tkinter.NW,)

photo_find_jobs= customtkinter.CTkImage(dark_image=Image.open("jobs_icon.png"))
find_jobs.configure(image=photo_find_jobs)


dashboard_frame=customtkinter.CTkFrame(logged_in_main_frame, fg_color=background_frame_color,corner_radius=0)
about_carture_frame=customtkinter.CTkFrame(logged_in_main_frame, fg_color=background_frame_color,corner_radius=0)



jobs_frame=customtkinter.CTkFrame(logged_in_main_frame, fg_color=background_frame_color,corner_radius=0)

job_left=customtkinter.CTkFrame(jobs_frame, fg_color=background_frame_color,corner_radius=0)
job_left.pack(fill='both',side='left')




def on_frame_configure_job_left(event=None):
    canvas_for_jobleft.itemconfig("all", width=canvas_for_jobleft.winfo_width())   
    canvas_for_jobleft.itemconfig("all", height=canvas_for_jobleft.winfo_height())   
    
    x1, y1, x2, y2 = canvas_for_jobleft.bbox("all")
    dashboard_width = job_left_scrolling_frame.winfo_width()
    dashboard_height = job_left_scrolling_frame.winfo_height()
    height = canvas_for_jobleft.winfo_height()
    width = canvas_for_jobleft.winfo_width()
    canvas_for_jobleft.config(scrollregion=(0, 0, max(x2, width), max(y2, height)))


def bind_mouse_function_job_left(event=None):
    canvas_for_jobleft.bind_all("<4>", on_mousewheel_function_job_left)
    canvas_for_jobleft.bind_all("<5>", on_mousewheel_function_job_left)
    canvas_for_jobleft.bind_all("<MouseWheel>", on_mousewheel_function_job_left)

def unbind_mouse_function_job_left(event=None):
    canvas_for_jobleft.unbind_all("<4>")
    canvas_for_jobleft.unbind_all("<5>")
    canvas_for_jobleft.unbind_all("<MouseWheel>")

def on_mousewheel_function_job_left(event):
    func = canvas_for_jobleft.xview_scroll if event.state & 1 else canvas_for_jobleft.yview_scroll 
    if event.num == 4 or event.delta > 0:
        func(-1, "units" )
    elif event.num == 5 or event.delta < 0:
        func(1, "units" )




outer_frame_job_left = customtkinter.CTkFrame(job_left, width=300, fg_color=background_frame_color,corner_radius=rounded_radius,)
outer_frame_job_left.pack(fill='both',side='top', expand=True,padx=0,pady=0)

vsb_job_left = customtkinter.CTkScrollbar(outer_frame_job_left,fg_color=background_frame_color,button_color='pink', orientation='vertical',corner_radius=rounded_radius)
vsb_job_left.pack(side="right",fill='y',)
hsb_job_left = customtkinter.CTkScrollbar(outer_frame_job_left,button_color='pink', orientation='horizontal')
hsb_job_left.pack(side="bottom",fill='x',)

canvas_for_jobleft = Canvas(outer_frame_job_left, highlightthickness=0,bg=background_frame_color)
canvas_for_jobleft.pack(fill='both',padx=10,pady=10, expand=True)

outer_frame_job_left.rowconfigure(0, weight=1)
outer_frame_job_left.columnconfigure(0, weight=1)
canvas_for_jobleft['yscrollcommand'] = vsb_job_left.set
canvas_for_jobleft['xscrollcommand'] = hsb_job_left.set
canvas_for_jobleft.bind("<Enter>", bind_mouse_function_job_left)
canvas_for_jobleft.bind("<Leave>", unbind_mouse_function_job_left)
vsb_job_left.configure(command= canvas_for_jobleft.yview)
hsb_job_left.configure(command= canvas_for_jobleft.xview)

job_left_scrolling_frame = customtkinter.CTkFrame(canvas_for_jobleft, fg_color=background_frame_color,corner_radius=rounded_radius,border_color='blue',border_width=1.50,)
canvas_for_jobleft.create_window(4, 4, window=job_left_scrolling_frame, anchor='nw')
job_left_scrolling_frame.bind("<Configure>", on_frame_configure_job_left)

def update_canvas_and_scroll_region_job_left():
    canvas_for_jobleft.update()
    canvas_for_jobleft.update_idletasks()
    canvas_for_jobleft.config(scrollregion=canvas_for_jobleft.bbox("all"))


# job_left_scrolling_frame

none_text=customtkinter.CTkLabel(job_left_scrolling_frame,text=None,text_color='black',font=('goergia',36,'bold'))
none_text.pack(fill='x',padx=10,pady=5)

build_your=customtkinter.CTkLabel(job_left_scrolling_frame,text="Build your",text_color='black',font=('goergia',36,'bold'))
build_your.pack(fill='x',padx=10,pady=2)
now_careeer=customtkinter.CTkLabel(job_left_scrolling_frame,text="Career",text_color='black',font=('goergia',40,'bold','italic'))
now_careeer.pack(fill='x',padx=10,)

none_text1=customtkinter.CTkLabel(job_left_scrolling_frame,text=None,text_color='black',font=('goergia',36,'bold'))
none_text1.pack(fill='x',padx=10,pady=5)

keyword_box=customtkinter.CTkEntry(job_left_scrolling_frame,placeholder_text='Keyword*',border_width=1.5,placeholder_text_color='black',fg_color='transparent',border_color='#904e00',font=('calibri',17,),height=35,corner_radius=rounded_radius)
keyword_box.pack(pady=10,padx=20,fill='x',)



location_one=customtkinter.CTkEntry(job_left_scrolling_frame,placeholder_text='Location*',border_width=1.5,placeholder_text_color='black',fg_color='transparent',border_color='#904e00',font=('calibri',17,),height=35,corner_radius=rounded_radius)
location_one.pack(pady=10,padx=20,fill='x',)



find_jobs_now=customtkinter.CTkButton(job_left_scrolling_frame,hover_color='black',text='Find jobs',fg_color='blue',text_color='white',height=35,corner_radius=rounded_radius,font=('calibri',17,),)
find_jobs_now.pack(pady=10,padx=20,fill='x',)



job_right=customtkinter.CTkFrame(jobs_frame, fg_color=background_frame_color,corner_radius=0)
job_right.pack(fill='both',expand=True,side='left')


def on_frame_configure_job_right(event=None):
    canvas_for_jobright.itemconfig("all", width=canvas_for_jobright.winfo_width())   
    canvas_for_jobright.itemconfig("all", height=canvas_for_jobright.winfo_height())   
    
    x1, y1, x2, y2 = canvas_for_jobright.bbox("all")
    dashboard_width = job_right_scrolling_frame.winfo_width()
    dashboard_height = job_right_scrolling_frame.winfo_height()
    height = canvas_for_jobright.winfo_height()
    width = canvas_for_jobright.winfo_width()
    canvas_for_jobright.config(scrollregion=(0, 0, max(x2, width), max(y2, height)))


def bind_mouse_function_job_right(event=None):
    canvas_for_jobright.bind_all("<4>", on_mousewheel_function_job_right)
    canvas_for_jobright.bind_all("<5>", on_mousewheel_function_job_right)
    canvas_for_jobright.bind_all("<MouseWheel>", on_mousewheel_function_job_right)

def unbind_mouse_function_job_right(event=None):
    canvas_for_jobright.unbind_all("<4>")
    canvas_for_jobright.unbind_all("<5>")
    canvas_for_jobright.unbind_all("<MouseWheel>")

def on_mousewheel_function_job_right(event):
    func = canvas_for_jobright.xview_scroll if event.state & 1 else canvas_for_jobright.yview_scroll 
    if event.num == 4 or event.delta > 0:
        func(-1, "units" )
    elif event.num == 5 or event.delta < 0:
        func(1, "units" )




outer_frame_job_right = customtkinter.CTkFrame(job_right, width=300, fg_color=background_frame_color,corner_radius=rounded_radius,border_color='white',border_width=1.50,)
outer_frame_job_right.pack(fill='both',side='top', expand=True,padx=0,pady=0)

vsb_job_right = customtkinter.CTkScrollbar(outer_frame_job_right,fg_color=background_frame_color,button_color='pink', orientation='vertical',corner_radius=rounded_radius)
vsb_job_right.pack(side="right",fill='y',)
hsb_job_right = customtkinter.CTkScrollbar(outer_frame_job_right,button_color='pink', orientation='horizontal')
hsb_job_right.pack(side="bottom",fill='x',)

canvas_for_jobright = Canvas(outer_frame_job_right, highlightthickness=0,bg=background_frame_color)
canvas_for_jobright.pack(fill='both',padx=10,pady=10, expand=True)

outer_frame_job_right.rowconfigure(0, weight=1)
outer_frame_job_right.columnconfigure(0, weight=1)
canvas_for_jobright['yscrollcommand'] = vsb_job_right.set
canvas_for_jobright['xscrollcommand'] = hsb_job_right.set
canvas_for_jobright.bind("<Enter>", bind_mouse_function_job_right)
canvas_for_jobright.bind("<Leave>", unbind_mouse_function_job_right)
vsb_job_right.configure(command= canvas_for_jobright.yview)
hsb_job_right.configure(command= canvas_for_jobright.xview)

job_right_scrolling_frame = customtkinter.CTkFrame(canvas_for_jobright,   fg_color=background_frame_color,corner_radius=rounded_radius,border_color='blue',border_width=1.50,)
canvas_for_jobright.create_window(4, 4, window=job_right_scrolling_frame, anchor='nw')
job_right_scrolling_frame.bind("<Configure>", on_frame_configure_job_right)

def update_canvas_and_scroll_region_job_right():
    canvas_for_jobright.update()
    canvas_for_jobright.update_idletasks()
    canvas_for_jobright.config(scrollregion=canvas_for_jobright.bbox("all"))



def find_jobs_button():
	dashboard_frame.pack_forget()
	about_carture_frame.pack_forget()
	about_applicatoin.configure(fg_color=navbar_background)
	dashbord_button.configure(fg_color=navbar_background)
	jobs_frame.pack(fill='both',side='top',anchor=tkinter.NW,expand=True)
	find_jobs.configure(fg_color=navbar_highlighted_colour)

def get_jobs_now(keyword,location):
    url_two=f'https://www.timesjobs.com/candidate/job-search.html?searchType=personalizedSearch&from=submit&searchTextSrc=&searchTextText=&txtKeywords={keyword}&txtLocation={location}'



    response=requests.get(url_two)
    soup=BeautifulSoup(response.content,'lxml')
    print(soup.title)
    jobs_upto_10=0
    job_box=soup.find(id="searchResultData").find_all('li',class_='clearfix job-bx wht-shd-bx')
    print(job_box)
    for each_job in job_box:
        job_title=each_job.find('a').text
        company_name=each_job.find(class_='joblist-comp-name').text.replace('\n','').replace("     (More Jobs)",'').strip()
        experience=each_job.find('ul',class_='top-jd-dtl clearfix').find('li').text.replace('card_travel','')

        data_job=f"{job_title}~{company_name}~{experience}"
        print(data_job.replace('\n','').strip())
        jobs_upto_10+=1
        if jobs_upto_10>10:
            break
    print("jel")
def get_job_forme():
	set_keyword=str(keyword_box.get()).replace(' ','+')
	location=str(keyword_box.get())
	get_jobs_now(set_keyword,location)
find_jobs_now.configure(command=get_job_forme)

find_jobs.configure(command=find_jobs_button)






img_welcome = customtkinter.CTkImage(light_image=Image.open('welcome_bg.png'))	

welcome_page_photo_width=10
welcome_page_photo_height=10
header_frame_in_dashboard=customtkinter.CTkFrame(dashboard_frame, fg_color=background_frame_color,corner_radius=0)
header_frame_in_dashboard.pack(side='top',padx=0,pady=0,fill='both',expand=True)


def on_frame_configure(event=None):
    canvas.itemconfig("all", width=canvas.winfo_width())   
    canvas.itemconfig("all", height=canvas.winfo_height())   
    
    x1, y1, x2, y2 = canvas.bbox("all")
    dashboard_width = dashboard_downward_frame.winfo_width()
    dashboard_height = dashboard_downward_frame.winfo_height()
    height = canvas.winfo_height()
    width = canvas.winfo_width()
    canvas.config(scrollregion=(0, 0, max(x2, width), max(y2, height)))


def bind_mouse_function(event=None):
    canvas.bind_all("<4>", on_mousewheel_function)
    canvas.bind_all("<5>", on_mousewheel_function)
    canvas.bind_all("<MouseWheel>", on_mousewheel_function)

def unbind_mouse_function(event=None):
    canvas.unbind_all("<4>")
    canvas.unbind_all("<5>")
    canvas.unbind_all("<MouseWheel>")

def on_mousewheel_function(event):
    func = canvas.xview_scroll if event.state & 1 else canvas.yview_scroll 
    if event.num == 4 or event.delta > 0:
        func(-1, "units" )
    elif event.num == 5 or event.delta < 0:
        func(1, "units" )




outer_frame = customtkinter.CTkFrame(dashboard_frame, width=300, fg_color=background_frame_color,corner_radius=rounded_radius,border_color='white',border_width=1.50,)
outer_frame.pack(fill='both',side='top', expand=True,padx=0,pady=0)

vsb = customtkinter.CTkScrollbar(outer_frame,fg_color=background_frame_color,button_color='pink', orientation='vertical',corner_radius=rounded_radius)
vsb.pack(side="right",fill='y',)
hsb = customtkinter.CTkScrollbar(outer_frame,button_color='pink', orientation='horizontal')
hsb.pack(side="bottom",fill='x',)

canvas = Canvas(outer_frame, highlightthickness=0,bg=background_frame_color)
canvas.pack(fill='both',padx=0,pady=0, expand=True)

outer_frame.rowconfigure(0, weight=1)
outer_frame.columnconfigure(0, weight=1)
canvas['yscrollcommand'] = vsb.set
canvas['xscrollcommand'] = hsb.set
canvas.bind("<Enter>", bind_mouse_function)
canvas.bind("<Leave>", unbind_mouse_function)
vsb.configure(command= canvas.yview)
hsb.configure(command= canvas.xview)

dashboard_downward_frame = customtkinter.CTkFrame(canvas,   fg_color=background_frame_color,corner_radius=rounded_radius,)
canvas.create_window(4, 4, window=dashboard_downward_frame, anchor='nw')
dashboard_downward_frame.bind("<Configure>", on_frame_configure)


title_of_=customtkinter.CTkLabel(dashboard_downward_frame,text='Trending Jobs',font=label_font_for_heading)
title_of_.pack()

#dash
three_jobs_lines1=customtkinter.CTkFrame(dashboard_downward_frame,   fg_color=background_frame_color,corner_radius=rounded_radius,)
three_jobs_lines1.pack(fill='x',pady=10,padx=10)
trending_job1=customtkinter.CTkButton(three_jobs_lines1,hover_color='black',anchor='w',text='Software engineer\n\nSalary: 60K-120K/MONTH',hover=False,fg_color='transparent',border_color='black',border_width=1.5, text_color='black',height=40,corner_radius=rounded_radius,font=('calibri',17,'bold'),)
trending_job1.pack(side='left',fill='x' ,padx=20,pady=10,expand=True)
trending_job2=customtkinter.CTkButton(three_jobs_lines1,hover_color='black',anchor='w',text='Data engineer\n\nSalary: 60K-135K/MONTH',hover=False,fg_color='transparent',border_color='black',border_width=1.5, text_color='black',height=40,corner_radius=rounded_radius,font=('calibri',17,'bold'),)
trending_job2.pack(side='left',fill='x' ,padx=20,pady=10,expand=True)
trending_job3=customtkinter.CTkButton(three_jobs_lines1,hover_color='black',anchor='w',text='Environmental engineer\n\nSalary: 30K-130K/MONTH',hover=False,fg_color='transparent',border_color='black',border_width=1.5, text_color='black',height=40,corner_radius=rounded_radius,font=('calibri',17,'bold'),)
trending_job3.pack(side='left',fill='x' ,padx=20,pady=10,expand=True)


three_jobs_lines2=customtkinter.CTkFrame(dashboard_downward_frame,   fg_color=background_frame_color,corner_radius=rounded_radius,)
three_jobs_lines2.pack(fill='x',pady=10,padx=10)
trending_job2_1=customtkinter.CTkButton(three_jobs_lines2,hover_color='black',anchor='w',text='Aerospace engineer\n\nSalary: 35K-105K/MONTH',hover=False,fg_color='transparent',border_color='black',border_width=1.5, text_color='black',height=40,corner_radius=rounded_radius,font=('calibri',17,'bold'),)
trending_job2_1.pack(side='left',fill='x' ,padx=20,pady=10,expand=True)
trending_job2_2=customtkinter.CTkButton(three_jobs_lines2,hover_color='black',anchor='w',text='Robotics engineer\n\nSalary: 70K-135K/MONTH ',hover=False,fg_color='transparent',border_color='black',border_width=1.5, text_color='black',height=40,corner_radius=rounded_radius,font=('calibri',17,'bold'),)
trending_job2_2.pack(side='left',fill='x' ,padx=20,pady=10,expand=True)
trending_job2_3=customtkinter.CTkButton(three_jobs_lines2,hover_color='black',anchor='w',text='Artificial intelligence\n\nSalary: 65k-135k/month',hover=False,fg_color='transparent',border_color='black',border_width=1.5, text_color='black',height=40,corner_radius=rounded_radius,font=('calibri',17,'bold'),)
trending_job2_3.pack(side='left',fill='x' ,padx=20,pady=10,expand=True)

three_jobs_lines3=customtkinter.CTkFrame(dashboard_downward_frame,   fg_color=background_frame_color,corner_radius=rounded_radius,)
three_jobs_lines3.pack(fill='x',pady=10,padx=10)
trending_job3_1=customtkinter.CTkButton(three_jobs_lines3,hover_color='black',anchor='w',text='Machine learning\n\nSalary: 69k-130k/month',hover=False,fg_color='transparent',border_color='black',border_width=1.5, text_color='black',height=40,corner_radius=rounded_radius,font=('calibri',17,'bold'),)
trending_job3_1.pack(side='left',fill='x' ,padx=20,pady=10,expand=True)
trending_job3_2=customtkinter.CTkButton(three_jobs_lines3,hover_color='black',anchor='w',text='Data management\n\nSalary: 24k-125k/month',hover=False,fg_color='transparent',border_color='black',border_width=1.5, text_color='black',height=40,corner_radius=rounded_radius,font=('calibri',17,'bold'),)
trending_job3_2.pack(side='left',fill='x' ,padx=20,pady=10,expand=True)
trending_job3_3=customtkinter.CTkButton(three_jobs_lines3,hover_color='black',anchor='w',text='Devops \n\nSalary: 77k-145k/month',hover=False,fg_color='transparent',border_color='black',border_width=1.5, text_color='black',height=40,corner_radius=rounded_radius,font=('calibri',17,'bold'),)
trending_job3_3.pack(side='left',fill='x' ,padx=20,pady=10,expand=True)


three_jobs_lines4=customtkinter.CTkFrame(dashboard_downward_frame,   fg_color=background_frame_color,corner_radius=rounded_radius,)
three_jobs_lines4.pack(fill='x',pady=10,padx=10)
trending_job4_1=customtkinter.CTkButton(three_jobs_lines4,hover_color='black',anchor='w',text='Frontend \n\nSalary: 45k-130k/month',hover=False,fg_color='transparent',border_color='black',border_width=1.5, text_color='black',height=40,corner_radius=rounded_radius,font=('calibri',17,'bold'),)
trending_job4_1.pack(side='left',fill='x' ,padx=20,pady=10,expand=True)
trending_job4_2=customtkinter.CTkButton(three_jobs_lines4,hover_color='black',anchor='w',text='Backend \n\nSalary: 68k-138k/month',hover=False,fg_color='transparent',border_color='black',border_width=1.5, text_color='black',height=40,corner_radius=rounded_radius,font=('calibri',17,'bold'),)
trending_job4_2.pack(side='left',fill='x' ,padx=20,pady=10,expand=True)
trending_job4_3=customtkinter.CTkButton(three_jobs_lines4,hover_color='black',anchor='w',text='App dev \n\nSalary: 35k-109k/month',hover=False,fg_color='transparent',border_color='black',border_width=1.5, text_color='black',height=40,corner_radius=rounded_radius,font=('calibri',17,'bold'),)
trending_job4_3.pack(side='left',fill='x' ,padx=20,pady=10,expand=True)


def update_canvas_and_scroll_region():
    canvas.update()
    canvas.update_idletasks()
    canvas.config(scrollregion=canvas.bbox("all"))







def on_frame_configure_about_frame(event=None):
    canvas_for_about.itemconfig("all", width=canvas_for_about.winfo_width())   
    canvas_for_about.itemconfig("all", height=canvas_for_about.winfo_height())   
    
    x1, y1, x2, y2 = canvas_for_about.bbox("all")
    dashboard_width = about_scrolling_frame.winfo_width()
    dashboard_height = about_scrolling_frame.winfo_height()
    height = canvas_for_about.winfo_height()
    width = canvas_for_about.winfo_width()
    canvas_for_about.config(scrollregion=(0, 0, max(x2, width), max(y2, height)))


def bind_mouse_function_about_frame(event=None):
    canvas_for_about.bind_all("<4>", on_mousewheel_function_about_frame)
    canvas_for_about.bind_all("<5>", on_mousewheel_function_about_frame)
    canvas_for_about.bind_all("<MouseWheel>", on_mousewheel_function_about_frame)


def unbind_mouse_function_about_frame(event=None):
    canvas_for_about.unbind_all("<4>")
    canvas_for_about.unbind_all("<5>")
    canvas_for_about.unbind_all("<MouseWheel>")

def on_mousewheel_function_about_frame(event):
    func = canvas_for_about.xview_scroll if event.state & 1 else canvas_for_about.yview_scroll 
    if event.num == 4 or event.delta > 0:
        func(-1, "units" )
    elif event.num == 5 or event.delta < 0:
        func(1, "units" )




outer_frame_about_frame = customtkinter.CTkFrame(about_carture_frame, width=300, fg_color=background_frame_color,corner_radius=rounded_radius,border_color='white',border_width=1.50,)
outer_frame_about_frame.pack(fill='both',side='top', expand=True,padx=0,pady=0)

vsb_about_frame = customtkinter.CTkScrollbar(outer_frame_about_frame,fg_color=background_frame_color,button_color='pink', orientation='vertical',corner_radius=rounded_radius)
vsb_about_frame.pack(side="right",fill='y',)
hsb_about_frame = customtkinter.CTkScrollbar(outer_frame_about_frame,button_color='pink', orientation='horizontal')
hsb_about_frame.pack(side="bottom",fill='x',)

canvas_for_about = Canvas(outer_frame_about_frame, highlightthickness=0,bg=background_frame_color)
canvas_for_about.pack(fill='both',padx=0,pady=0, expand=True)

outer_frame_about_frame.rowconfigure(0, weight=1)
outer_frame_about_frame.columnconfigure(0, weight=1)
canvas_for_about['yscrollcommand'] = vsb_about_frame.set
canvas_for_about['xscrollcommand'] = hsb_about_frame.set
canvas_for_about.bind("<Enter>", bind_mouse_function_about_frame)
canvas_for_about.bind("<Leave>", unbind_mouse_function_about_frame)
vsb_about_frame.configure(command= canvas_for_about.yview)
hsb_about_frame.configure(command= canvas_for_about.xview)

about_scrolling_frame = customtkinter.CTkFrame(canvas_for_about,   fg_color=background_frame_color,corner_radius=rounded_radius,)
canvas_for_about.create_window(4, 4, window=about_scrolling_frame, anchor='nw')
about_scrolling_frame.bind("<Configure>", on_frame_configure_about_frame)


bold_About=customtkinter.CTkLabel(about_scrolling_frame,text='About',font=label_font_for_heading)
bold_About.pack(anchor=tkinter.W,pady=20)
about_info="Jobs happen. Employment happens. Careers sometimes happen. More often than not, all of this happening, happens by chance or opportunity rather than by design. At Carture you take charge of your career and design your future so that your career meets your needs, values and strengths."
about_box=customtkinter.CTkTextbox(about_scrolling_frame,wrap='word' ,state="normal",fg_color='white',text_color='black',corner_radius=0,border_width=0,border_color='black',font=content_font)
about_box.pack(anchor=tkinter.N,fill='both',)
about_box.insert("0.1", about_info)
about_box.configure(state='disabled')

what_we_do_About=customtkinter.CTkLabel(about_scrolling_frame,text='What we do',font=label_font_for_heading)
what_we_do_About.pack(anchor=tkinter.W,pady=20)
what_we_do_About_info="Carture works with you to define what you want to do and where you really want to go with your career. Carture works with you to clarify your values, identify your strengths and discover where and what opportunities would fit who you are. Carture supports you to build your plan and pathway to get to where you want to be. Carture has built career pathways for clients in a broad spectrum of sectors including tradies, education, volunteers, government agencies and international agencies."

about_box2=customtkinter.CTkTextbox(about_scrolling_frame,activate_scrollbars=False,wrap='word' ,state="normal",fg_color='white',text_color='black',corner_radius=0,border_width=0,border_color='black',font=content_font)
about_box2.pack(anchor=tkinter.N,fill='both',)
about_box2.insert("0.1", what_we_do_About_info)
about_box2.configure(state='disabled')



def update_canvas_and_scroll_region_about_frame():
    canvas_for_about.update()
    canvas_for_about.update_idletasks()
    canvas_for_about.config(scrollregion=canvas_for_about.bbox("all"))

image_path = "welcome_bg.png"
set_True=True

def resize_image():
    global welcome_page_photo_width
    global welcome_page_photo_height
    app.update()
    frame_width = header_frame_in_dashboard.winfo_width()
    frame_height = header_frame_in_dashboard.winfo_height()
    global set_True
    print(set_True)
    if set_True:
        welcome_page_photo_height = frame_height
        welcome_page_photo_width = frame_width
        print(welcome_page_photo_width, True)
        img_welcome = Image.open(image_path)
        img_welcome = img_welcome.resize((welcome_page_photo_width, welcome_page_photo_height))
        photo2 = ImageTk.PhotoImage(img_welcome)
        label2.configure(image=photo2)
        label2.image = photo2
        set_True = False


img_welcome = Image.open(image_path)
img_welcome=img_welcome.resize((welcome_page_photo_width,welcome_page_photo_height))
photo2 = ImageTk.PhotoImage(img_welcome)
label2 = Label(header_frame_in_dashboard, image=photo2,bg=background_frame_color)

  




def pack_about_frame():
	dashboard_frame.pack_forget()
	jobs_frame.pack_forget()
	dashbord_button.configure(fg_color=navbar_background)
	about_applicatoin.configure(fg_color=navbar_highlighted_colour)
	find_jobs.configure(fg_color=navbar_background)
	about_carture_frame.pack(fill='both',side='top',anchor=tkinter.NW,expand=True)


about_applicatoin.configure(command=pack_about_frame)

logout_btn_color='#ebebf2'



def logout():
	
	app.quit()



def dashboard_frame_pack():
	about_applicatoin.configure(fg_color=navbar_background)
	dashbord_button.configure(fg_color=navbar_highlighted_colour)
	find_jobs.configure(fg_color=navbar_background)
	jobs_frame.pack_forget()
	about_carture_frame.pack_forget()
	label2.pack(fill='both',expand=True,side='left',anchor=tkinter.W)

	dashboard_frame.pack(fill='both',side='top',anchor=tkinter.NW,expand=True)

	
	canvas.after(0, update_canvas_and_scroll_region)
	label2.update()
	resize_image()
	
	
dashbord_button.configure(command=dashboard_frame_pack)

def dashboard_frame_pack_forget():
	dashboard_frame.pack_forget()
	logout_btn.pack_forget()
	label2.pack_forget()
	header_frame_in_dashboard.pack_forget()


logout_btn.configure(command=logout)


login_in_screen()
app.mainloop()
