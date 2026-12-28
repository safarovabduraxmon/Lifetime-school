from django.shortcuts import render, redirect
from django.contrib import messages
from django.urls import reverse
from django.http import HttpResponse
from .models import Course, Teacher, GalleryItem, Testimonial, Application

def common():
    return {"phone_display": "(97) 237 44 99", "phone_link": "+998972374499"}

def home(request):
    context = common()
    context.update({
        "courses": Course.objects.filter(is_active=True)[:3],
        "testimonials": Testimonial.objects.filter(is_active=True)[:3],
    })
    return render(request, "core/home.html", context)

def about(request): return render(request, "core/about.html", common())
def courses(request): return render(request, "core/courses.html", {**common(), "courses": Course.objects.filter(is_active=True)})
def teachers(request): return render(request, "core/teachers.html", {**common(), "teachers": Teacher.objects.filter(is_active=True)})
def gallery(request): return render(request, "core/gallery.html", {**common(), "items": GalleryItem.objects.filter(is_active=True)})
def contact(request):
    if request.method == "POST":
        full_name = request.POST.get("full_name", "").strip()
        phone = request.POST.get("phone", "").strip()
        course = request.POST.get("course", "").strip()
        message = request.POST.get("message", "").strip()
        if full_name and phone and course:
            Application.objects.create(full_name=full_name, phone=phone, course=course, message=message)
            return redirect("thanks")
        messages.error(request, "Iltimos, ism, telefon va kursni to‘liq kiriting.")
    return render(request, "core/contact.html", common())

def thanks(request): return render(request, "core/thanks.html", common())
def robots(request): return HttpResponse("User-agent: *\nAllow: /\nSitemap: /sitemap.xml\n", content_type="text/plain")
