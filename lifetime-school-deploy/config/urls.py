from django.contrib import admin
from django.urls import path
from django.contrib.sitemaps.views import sitemap
from core.sitemaps import StaticViewSitemap
from core import views

sitemaps = {"static": StaticViewSitemap}
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("biz-haqimizda/", views.about, name="about"),
    path("kurslar/", views.courses, name="courses"),
    path("oqituvchilar/", views.teachers, name="teachers"),
    path("galereya/", views.gallery, name="gallery"),
    path("aloqa/", views.contact, name="contact"),
    path("ariza-yuborildi/", views.thanks, name="thanks"),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
    path("robots.txt", views.robots, name="robots"),
]
