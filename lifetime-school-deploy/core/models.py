from django.db import models

class Course(models.Model):
    title = models.CharField("Kurs nomi", max_length=120)
    slug = models.SlugField(unique=True)
    short_description = models.CharField("Qisqa tavsif", max_length=220)
    description = models.TextField("Batafsil ma'lumot", blank=True)
    duration = models.CharField("Davomiyligi", max_length=80, blank=True)
    level = models.CharField("Daraja", max_length=80, blank=True)
    icon = models.CharField("Belgi (emoji)", max_length=12, default="✦")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField("Saytda ko'rsatish", default=True)
    class Meta:
        ordering = ["order", "title"]
        verbose_name = "Kurs"
        verbose_name_plural = "Kurslar"
    def __str__(self): return self.title

class Teacher(models.Model):
    full_name = models.CharField("Ism-familiya", max_length=120)
    position = models.CharField("Lavozim / yo'nalish", max_length=120)
    bio = models.TextField("Ma'lumot", blank=True)
    photo = models.CharField(max_length=255, blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField("Saytda ko'rsatish", default=True)
    class Meta:
        ordering = ["order", "full_name"]
        verbose_name = "O'qituvchi"
        verbose_name_plural = "O'qituvchilar"
    def __str__(self): return self.full_name

class GalleryItem(models.Model):
    title = models.CharField("Sarlavha", max_length=120)
    image = models.CharField(max_length=255, blank=True, null=True)
    caption = models.CharField("Izoh", max_length=240, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField("Saytda ko'rsatish", default=True)
    class Meta:
        ordering = ["order", "-id"]
        verbose_name = "Galereya rasmi"
        verbose_name_plural = "Galereya"
    def __str__(self): return self.title

class Testimonial(models.Model):
    full_name = models.CharField("Ism", max_length=100)
    result = models.CharField("Natija / kurs", max_length=100, blank=True)
    quote = models.TextField("Fikr")
    is_active = models.BooleanField("Saytda ko'rsatish", default=True)
    class Meta:
        verbose_name = "O'quvchi fikri"
        verbose_name_plural = "O'quvchilar fikrlari"
    def __str__(self): return self.full_name

class Application(models.Model):
    COURSE_CHOICES = [("IELTS", "IELTS"), ("CEFR", "CEFR"), ("Kids English", "Kids English"), ("Boshqa", "Boshqa")]
    full_name = models.CharField("Ism-familiya", max_length=120)
    phone = models.CharField("Telefon", max_length=30)
    course = models.CharField("Kurs", max_length=40, choices=COURSE_CHOICES)
    message = models.TextField("Izoh", blank=True)
    created_at = models.DateTimeField("Yuborilgan vaqt", auto_now_add=True)
    is_contacted = models.BooleanField("Bog'lanildi", default=False)
    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Ariza"
        verbose_name_plural = "Arizalar"
    def __str__(self): return f"{self.full_name} — {self.course}"
