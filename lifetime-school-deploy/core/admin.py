from django.contrib import admin
from .models import Course, Teacher, GalleryItem, Testimonial, Application

admin.site.site_header = "LIFETIME — boshqaruv paneli"
admin.site.site_title = "LIFETIME Admin"
admin.site.index_title = "Sayt kontentini boshqarish"

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "level", "duration", "is_active")
    list_editable = ("is_active",)
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "short_description")

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("full_name", "position", "is_active")
    list_editable = ("is_active",)
    search_fields = ("full_name", "position")

@admin.register(GalleryItem)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_active")
    list_editable = ("order", "is_active")

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("full_name", "result", "is_active")
    list_editable = ("is_active",)

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone", "course", "created_at", "is_contacted")
    list_filter = ("course", "is_contacted", "created_at")
    list_editable = ("is_contacted",)
    search_fields = ("full_name", "phone")
    readonly_fields = ("created_at",)
