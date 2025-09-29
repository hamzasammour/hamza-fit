from django.urls import path
from . import views

app_name = 'fit_app'

urlpatterns = [
    path("profile/", views.profile, name="profile"),
    path("set-goal/", views.set_goal, name="set_goal"),
    path("plans/", views.plans_list, name="plans_list"),
    path("plans/<int:plan_id>/", views.plan_detail, name="plan_detail"),
    path("choose-plan/<int:plan_id>/", views.choose_plan, name="choose_plan"),
    path("rate-plan/<int:plan_id>/", views.rate_plan, name="rate_plan"),
     path("delete-user-plan/<int:plan_id>/", views.delete_user_plan, name="delete_user_plan"),


]