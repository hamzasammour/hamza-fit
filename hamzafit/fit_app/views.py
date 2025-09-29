from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from accounts.models import User
from .models import Profile, Goal, Plan, UserPlan, Rating


def profile(request):
    user_id = request.session.get("user_id")
    if not user_id:
        messages.warning(request, "You need to login first.")
        return redirect("accounts:login")

    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        messages.error(request, "User not found.")
        return redirect("accounts:login")

    profile = Profile.objects.filter(user=user).first()

    # ✅ جلب الخطة النشطة
    active_plan = UserPlan.objects.filter(user=user, status="active").select_related("plan").first()

    return render(request, "profile.html", {
        "user_id": user_id,
        "current_user": user,
        "profile": profile,
        "active_plan": active_plan,
    })




def set_goal(request):
    user_id = request.session.get("user_id")
    if not user_id:
        return redirect("accounts:login")

    user = get_object_or_404(User, id=user_id)

    if request.method == "POST":
        goal_id = request.POST.get("goal")
        goal = Goal.objects.filter(id=goal_id).first()

        profile, _ = Profile.objects.get_or_create(user=user)
        profile.goal = goal
        profile.height = float(request.POST.get("height") or 0) or None
        profile.weight = float(request.POST.get("weight") or 0) or None
        profile.age = int(request.POST.get("age") or 0) or None
        profile.activity_level = request.POST.get("activity_level") or None
        profile.save()

        messages.success(request, "Profile updated successfully!")
        return redirect("fit_app:profile")

    goals = Goal.objects.all()
    return render(request, "set_goal.html", {
        "goals": goals,
        "user_id": user_id,
        "current_user": user,   # ✅ إضافة
    })


def plans_list(request):
    user_id = request.session.get("user_id")
    user = None
    if user_id:
        user = get_object_or_404(User, id=user_id)

    general_plans = Plan.objects.filter(target_goal__name="General Fitness")
    plans = general_plans

    if user:
        profile = Profile.objects.filter(user=user).first()
        if profile:
            qs = Plan.objects.all()
            if profile.goal:
                qs = qs.filter(target_goal=profile.goal)
            if profile.age:
                qs = qs.filter(min_age__lte=profile.age, max_age__gte=profile.age)
            if profile.activity_level:
                qs = qs.filter(activity_level=profile.activity_level)
            if getattr(user, "gender", None):
                qs = qs.filter(gender_specific__in=[user.gender, "Both"])

            plans = qs if qs.exists() else general_plans

    return render(request, "plans_list.html", {
        "plans": plans,
        "general_plans": general_plans,
        "user_id": user_id,
        "current_user": user,   # ✅ إضافة
    })


def plan_detail(request, plan_id):
    user_id = request.session.get("user_id")
    user = None
    if user_id:
        user = User.objects.filter(id=user_id).first()

    plan = get_object_or_404(Plan, id=plan_id)
    return render(request, "plan_detail.html", {
        "plan": plan,
        "user_id": user_id,
        "current_user": user,   # ✅ إضافة
    })


def choose_plan(request, plan_id):
    user_id = request.session.get("user_id")
    if not user_id:
        return redirect("accounts:login")

    user = get_object_or_404(User, id=user_id)
    plan = get_object_or_404(Plan, id=plan_id)

    if not UserPlan.objects.filter(user=user, plan=plan, status="active").exists():
        UserPlan.objects.create(user=user, plan=plan)
        messages.success(request, f"You have chosen the plan: {plan.title}")
    else:
        messages.info(request, "You already have this plan active.")

    return redirect("fit_app:profile")


def rate_plan(request, plan_id):
    user_id = request.session.get("user_id")
    if not user_id:
        return redirect("accounts:login")

    user = get_object_or_404(User, id=user_id)
    plan = get_object_or_404(Plan, id=plan_id)

    if request.method == "POST":
        stars = int(request.POST.get("stars") or 1)
        stars = max(1, min(stars, 5))
        comment = request.POST.get("comment", "")

        Rating.objects.update_or_create(
            user=user, plan=plan,
            defaults={"stars": stars, "comment": comment}
        )
        messages.success(request, f"Plan rated with {stars} stars!")

    return render(request, "rate_plan.html", {
        "plan": plan,
        "user_id": user_id,
        "current_user": user,   # ✅ إضافة
    })



def delete_user_plan(request, plan_id):
    user_id = request.session.get("user_id")
    if not user_id:
        messages.warning(request, "You need to login first.")
        return redirect("accounts:login")

    # نتأكد إن الخطة تخص نفس المستخدم
    user_plan = get_object_or_404(UserPlan, id=plan_id, user_id=user_id)
    user_plan.delete()
    messages.success(request, "✅ Your active plan has been deleted successfully.")
    return redirect("fit_app:profile")



