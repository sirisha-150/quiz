# from django.shortcuts import render
# from django.http import HttpResponse
# from django.core.mail import send_mail
# from django.conf import settings

# def members(request):
#     return HttpResponse("Hello world")

# def send_email_view(request):
#     subject ='Welcome to My Django App.'
#     message ='This is a test email sent from a Django project.'
#     recipient_list = ['parimalakandukuri7@gmail.com']

#     from_email=settings.EMAIL_HOST_USER

#     send_mail(subject,message,from_email,recipient_list)

#     return HttpResponse("Email has been sent.")


# from django.shortcuts import render,redirect,get_object_or_404
# from django.http import HttpResponse
# from django.core.mail import send_mail
# from django.conf import settings
# from django.utils import timezone
# from datetime import timedelta
# from django.contrib import messages
# from .models import Member, OTP, Product
# from .utils import generate_otp, send_otp_email

# def members(request):
#     return HttpResponse("Hello world")

# def send_email_view(request):
#     if request.method == 'POST':
#         subject = request.POST.get('subject')
#         message = request.POST.get('message')
#         recipient_email = request.POST.get('email')

#         from_email = settings.EMAIL_HOST_USER
#         recipient_list = [recipient_email]

#         send_mail(subject, message, from_email, recipient_list)
#         return HttpResponse("Email has been sent.")
    
#     return render(request, 'send.html')   

# def register_user(request):
#     if request.method == "POST":
#         firstname = request.POST.get("firstname")
#         lastname = request.POST.get("lastname")
#         email = request.POST.get("email")
#         password = request.POST.get("password")
#         confirmpassword = request.POST.get("confirmpassword")

#         if password != confirmpassword:
#             messages.error(request, "Passwords do not match")
#             return render(request, "register.html")

#         Member.objects.create(
#             firstname=firstname,
#             lastname=lastname,
#             email=email,
#             password=password 
#         )
#         messages.success(request, "Registration successful. Please log in.")
#         return redirect('login')

#     return render(request, 'register.html')


# def login(request):
#     if request.method == 'POST':

#         email = request.POST.get('email')
#         password = request.POST.get('password')

#         user = Member.objects.filter(email=email, password=password).first()
#         if user:
#             code = generate_otp() 
#             otp = OTP.objects.create(
#                 member=user,
#                 code=code,
#                 expires_at=timezone.now() + timedelta(minutes=5)
#             )
#             send_otp_email(user, code)

#             request.session['otp_member_id'] = user.id
#             request.session['otp_id'] = otp.id

#             messages.info(request, "OTP sent to your email.")
#             return redirect('verify_otp')
#         else:
#             messages.error(request, "Invalid email or password")

#     return render(request, 'login.html')


# def verify_otp(request):
#     member_id = request.session.get('otp_member_id')
#     otp_id = request.session.get('otp_id')

#     if not member_id or not otp_id:
#         messages.error(request, "Session expired. Please log in again.")
#         return redirect('login')

#     member = get_object_or_404(Member, id=member_id)
#     otp = get_object_or_404(OTP, id=otp_id, member=member)

#     if request.method == "POST":
       
#         entered_code = (request.POST.get('otp') or "").strip()
       
#         if otp.is_used:
#             messages.error(request, "This OTP has already been used.")
#             return redirect('login')
#         if otp.is_expired():
#             messages.error(request, "OTP expired. Please log in again.")
#             return redirect('login')
#         if otp.code != entered_code:
#             messages.error(request, "Invalid OTP.")
#         else:
#             otp.is_used = True
#             otp.save()
#             otp.delete()
#             request.session.pop('otp_id', None)
#             request.session.pop('otp_memeber_id', None)

#             messages.success(request, f"Welcome {member.firstname}!")
#             return render(request, 'admin_dashboard.html', {'user': member})

#     return render(request, 'verify_otp.html', {'email': member.email})
                                               
# def admin_dashboard(request, id=None):

#     if request.method == "POST":
#         productname = request.POST.get("productName")
#         quantity = request.POST.get("quantity")
#         quality = request.POST.get("quality")

#         if id:  # update existing product
#             product = get_object_or_404(product, id=id)
#             product.productname = productname
#             product.quantity = quantity
#             product.quality = quality
#             product.save()
#         else:  # create new product
#            product.objects.create(
#                 productname=productname,
#                 quantity=quantity,
#                 quality=quality
#             )

#         return redirect('admin_dashboard')  # refresh page with updated list
#     products = Product.objects.all()
#     return render(request, "admin_dashboard.html", {"products": products})



# def delete_product(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     product.delete()
#     return redirect("admin_dashboard")


# def edit_product(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     if request.method == "POST":
#         product.Productname = request.POST.get("Productname")
#         product.quantity = request.POST.get("Quantity")
#         product.quality = request.POST.get("quality")
#         product.save()
#         return redirect("admin_dashboard")
#     return render(request, "edit_product.html", {"product": product})



from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages
from .models import myUser,Product,Order,Member,OTP
from .forms import ProductForm
from .utils import generate_otp, send_otp_email
from datetime import timedelta
from django.utils import timezone
from django.conf import settings
from django.core.mail import send_mail
from django.contrib.auth import authenticate
from django.contrib import messages
from django.shortcuts import render, redirect
from django.utils import timezone
from datetime import timedelta


def members(request):
    return HttpResponse("Hello world")

def send_email_view(request):
    if request.method == 'POST':
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        recipient_email = request.POST.get('email')

        from_email = settings.EMAIL_HOST_USER

        recipient_list = [recipient_email]

        send_mail(subject, message, from_email, recipient_list)
        return HttpResponse("Email has been sent.")
    
    return render(request, 'send.html')   


def register(request):
    if request.method == "POST":
        firstname = request.POST.get("firstname")        
        lastname =  request.POST.get("lastname")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirmpassword = request.POST.get("confirmpassword")
        panel = request.POST.get("panel","")

        if password != confirmpassword:
            return render(request,"register.html",{"msg":"passwords are not matched"})
        else:
            myUser.objects.create(
                firstname=firstname,
                lastname=lastname,
                email=email,
                password=password,
                panel=panel,
            )
            return redirect("login")
        
    return render(request,"register.html")


from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from .models import myUser, OTP
import random

# 🔹 Generate 6-digit OTP
def generate_otp():
    return str(random.randint(100000, 999999))

def send_otp_email(user, code):
    subject = "Your OTP Code"
    message = f"Hello {user.firstname},\n\nYour OTP is: {code}\nIt will expire in 5 minutes."
    from_email = settings.EMAIL_HOST_USER
    recipient_list = [user.email]

    send_mail(subject, message, from_email, recipient_list)
    print(f"✅ OTP {code} sent to {user.email}")
    
# 🔹 Login View
def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = myUser.objects.filter(email=email, password=password).first()

        if user:
            # Generate OTP
            code = generate_otp()
            otp = OTP.objects.create(
                user=user,
                code=code,
                expires_at=timezone.now() + timedelta(minutes=5)
            )

            # Send OTP
            send_otp_email(user, code) 

            # Store in session
            request.session['otp_user_id'] = user.id
            request.session['otp_id'] = otp.id
            request.session['otp_panel'] = user.panel 
            request.session['user_email'] = user.email

            messages.info(request, "OTP sent to your email.")
            return redirect("verify_otp")

        else:
            messages.error(request, "Invalid email or password.")
            return redirect("login")

    return render(request, "login.html")

def verify_otp(request):
    if request.method == "POST":
        entered_digits = [
            request.POST.get("otp1", ""),
            request.POST.get("otp2", ""),
            request.POST.get("otp3", ""),
            request.POST.get("otp4", ""),
            request.POST.get("otp5", ""),
            request.POST.get("otp6", "")
        ]
        entered_code = "".join(entered_digits)

        try:
            otp_id = request.session.get('otp_id')
            user_id = request.session.get('otp_user_id')
            panel = request.session.get('otp_panel')   # ✅ admin or user

            otp = OTP.objects.get(id=otp_id, user_id=user_id)

            if otp.code == entered_code and otp.expires_at > timezone.now():
                messages.success(request, "Login successful!")
                request.session["user_id"] = user_id
                request.session["myuser_id"] = user_id  # for your userboard/orders

                # ✅ Redirect based on role
                if panel == "admin":
                    return redirect("admin_dashboard")
                else:
                    return redirect("userboard")

            else:
                messages.error(request, "Invalid or expired OTP.")
                return redirect("verify_otp")

        except OTP.DoesNotExist:
            messages.error(request, "OTP not found. Try logging in again.")
            return redirect("login")

    email = request.session.get("user_email", "")
    return render(request, "verify_otp.html", {"email": email})  


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Product, myUser, Order
from .forms import ProductForm



def admin_dashboard(request):
    admin_name = request.session.get("user_email", "Admin")
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    if request.method == "POST":
        product_name = request.POST.get("product", "")
        quality = request.POST.get("quality", "")
        quantity = request.POST.get("quantity", "")

        if product_name and quality and quantity:
            try:
                Product.objects.create(
                    product=product_name,
                    quality=quality,
                    quantity=int(quantity),
                    admin_name=admin_name   # if you changed to CharField
                )
                return redirect("admin_dashboard")
            except ValueError:
                messages.error(request, "Quantity must be a number.")
        else:
            messages.error(request, "All fields are required.")

    all_products = Product.objects.filter(admin_name=admin_name)

    return render(request, "admin_dashboard.html", {
        "data": all_products,
        "admin_name": admin_name,
    })




def resend_otp(request):
    user_id = request.session.get("otp_user_id")
    otp_id = request.session.get("otp_id")

    if not user_id:
        messages.error(request, "Session expired. Please login again.")
        return redirect("login")

    try:
        user = myUser.objects.get(id=user_id)

        # Generate new OTP
        code = generate_otp()
        otp = OTP.objects.create(
            user=user,
            code=code,
            expires_at=timezone.now() + timedelta(minutes=5)
        )

        # Send OTP
        send_otp_email(user, code)

        # Update session
        request.session["otp_id"] = otp.id

        messages.success(request, "A new OTP has been sent to your email.")
    except myUser.DoesNotExist:
        messages.error(request, "User not found. Please login again.")
        return redirect("login")

    return redirect("verify_otp")

# ----------------- CRUD PRODUCTS -----------------
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm()
    return render(request, "add_product.html", {"form": form})


def product_list(request):
    all_products = Product.objects.all()
    return render(request, "product_list.html", {"products": all_products})


def edit_product(request, pk):
    prod = get_object_or_404(Product, pk=pk)

    if request.method == "POST":
        product_name = request.POST.get("product")
        quality = request.POST.get("quality")
        quantity = request.POST.get("quantity")

        if product_name and quality and quantity:  # prevent NULL values
            prod.product = product_name
            prod.quality = quality
            prod.quantity = int(quantity)  # ensure integer
            prod.save()
            return redirect("product_list")

    return render(request, "edit_product.html", {"product": prod})


def delete_product(request, pk):
    prod = get_object_or_404(Product, pk=pk)
    prod.delete()
    return redirect("product_list")


# ----------------- USER DASHBOARD -----------------
def userboard(request):
    data = Product.objects.all()
    myuser_id = request.session.get('myuser_id')
    current_user = get_object_or_404(myUser, id=myuser_id)
    return render(request, "userboard.html", {"data": data, "user": current_user.firstname})


# ----------------- PURCHASE PRODUCT -----------------
def purchase_product(request):
    if request.method == 'POST':
        product_id = request.POST.get('product_id')
        buy_quantity = int(request.POST.get('buy_quantity', 1))

        prod = get_object_or_404(Product, id=product_id)

        if buy_quantity <= 0:
            messages.error(request, "Quantity must be at least 1.")
            return redirect('userboard')

        if buy_quantity > prod.quantity:
            messages.error(request, "Not enough stock available.")
            return redirect('userboard')

        # reduce quantity
        prod.quantity -= buy_quantity
        prod.save()

        # fetch the logged-in myUser
        myuser_id = request.session.get('myuser_id')
        if not myuser_id:
            messages.error(request, "You must be logged in to purchase.")
            return redirect('login')

        current_user = get_object_or_404(myUser, id=myuser_id)

        # create order
        Order.objects.create(user=current_user, product=prod, quantity_bought=buy_quantity)

        messages.success(request, f"Successfully purchased {buy_quantity} of {prod.product}.")
        return redirect('userboard')

    return redirect('userboard')


# ----------------- ORDERS -----------------
def admin_orders(request):
    myuser_id = request.session.get('myuser_id')
    current_admin = get_object_or_404(myUser, id=myuser_id)

    # Get orders only for products owned by this admin
    orders = Order.objects.filter(product__admin=current_admin)

    return render(request, 'adminorders.html', {'orders': orders})


def user_orders(request):
    myuser_id = request.session.get('myuser_id')
    if not myuser_id:
        messages.error(request, "Please log in to see your orders.")
        return redirect('login')

    current_user = get_object_or_404(myUser, id=myuser_id)
    orders = Order.objects.filter(user=current_user)
    return render(request, 'userorders.html', {'orders': orders})












# # accounts/views.py
# from django.contrib import messages
# from django.contrib.auth import authenticate, login, logout
# from django.contrib.auth.decorators import login_required
# from django.shortcuts import render, redirect
# from .forms import SignUpForm, SignInForm


# def signup_view(request):
#     if request.method == 'POST':
#         form = SignUpForm(request.POST)
#         if form.is_valid():
#             # Save the user to DB
#             user = form.save()
#             # Automatically log them in
#             login(request, user)
#             messages.success(request, "Account created successfully!")
#             return redirect('home')
#         else:
#             messages.error(request, "Please correct the errors below.")
#     else:
#         form = SignUpForm()

#     return render(request, 'sign_up.html', {'form': form})


# def signin_view(request):
#     if request.user.is_authenticated:
#         return redirect('home')

#     if request.method == 'POST':
#         form = SignInForm(request, data=request.POST)
#         if form.is_valid():
#             username = form.cleaned_data.get('username')
#             password = form.cleaned_data.get('password')

#             user = authenticate(request, username=username, password=password)
#             if user is not None:
#                 login(request, user)
#                 messages.success(request, "Logged in successfully!")
#                 return redirect('home')
#             else:
#                 messages.error(request, "Invalid username or password.")
#         else:
#             messages.error(request, "Invalid username or password.")
#     else:
#         form = SignInForm()

#     return render(request, 'sign_in.html', {'form': form})


# def signout_view(request):
#     logout(request)
#     messages.info(request, "You have been logged out.")
#     return redirect('sign_in')


# @login_required
# def home(request):
#     return render(request, 'home.html')




