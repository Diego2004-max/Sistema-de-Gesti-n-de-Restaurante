from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("", views.core_home, name="home"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("chart/top-dishes/", views.chart_top_dishes, name="chart_top_dishes"),
    path("chart/monthly-income/", views.chart_monthly_income, name="chart_monthly_income"),
]
