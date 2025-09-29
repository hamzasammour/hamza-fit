from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import User


# 🏠 Home page
def home(request):
    user_id = request.session.get("user_id")
    user = None
    if user_id:
        user = User.objects.filter(id=user_id).first()
    return render(request, "home.html", {"user_id": user_id, "current_user": user})


# 📝 Register
def register(request):
    if request.method == "POST":
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        gender = request.POST.get("gender")
        phone = request.POST.get("phone")
        city = request.POST.get("city")

        # تحقق لو الإيميل مستخدم قبل
        if User.objects.filter(email=email).exists():
            messages.error(request, "This email is already registered.")
            return redirect("accounts:register")

        # إنشاء مستخدم جديد
        newUser = User.objects.create(
            full_name=full_name,
            email=email,
            password=password,  # ⚠️ للتجربة فقط (غير مشفر)
            gender=gender,
            phone=phone,
            city=city,
        )

        # حفظ الـ user_id في الـ session
        request.session["user_id"] = newUser.id


        # رسالة نجاح
        messages.success(request, f"Welcome {newUser.full_name}, you are registered and logged in!")

        return redirect("fit_app:profile")
    
    
    return render(request, "register.html")


def login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        
         # البحث عن المستخدم
        user = User.objects.filter(email=email, password=password).first()

        if user:
            # حفظ الـ user_id في السيشن
            request.session["user_id"] = user.id

            # رسالة ترحيب
            messages.success(request, f"Welcome back, {user.full_name}!")

            # إعادة التوجيه للبروفايل
            return redirect("fit_app:profile")
        else:
            # رسالة خطأ
            messages.error(request, "Invalid email or password")
            return redirect("accounts:login")

    # لو GET → عرض صفحة تسجيل الدخول + تمرير user_id و user
    user_id = request.session.get("user_id")
    current_user = None
    if user_id:
        current_user = User.objects.filter(id=user_id).first()

    return render(request, "login.html", {
        "user_id": user_id,
        "current_user": current_user
    })




# 🚪 Logout
def logout(request):
    request.session.flush()  # حذف كل بيانات السيشن
    messages.info(request, "You have been logged out.")
    return redirect("accounts:home")


def about(request):
        
    user_id = request.session.get("user_id")
    current_user = None
    if user_id:
        current_user = User.objects.filter(id=user_id).first()

    return render(request, "about.html", {
        "user_id": user_id,
        "current_user": current_user,  # ✅ إضافة
    })


def contact(request):
    user_id = request.session.get("user_id")
    current_user = None
    if user_id:
        current_user = User.objects.filter(id=user_id).first()

    return render(request, "contact.html", {
        "user_id": user_id,
        "current_user": current_user,  # ✅ إضافة
    })