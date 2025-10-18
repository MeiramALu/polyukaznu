from django.db import models
# The imports below were removed as they are unnecessary for django-cleanup:
# from django_cleanup import cleanup
# from django_cleanup.signals import cleanup_post_delete

class News(models.Model):
    # @cleanup <--- REMOVED
    title = models.CharField(max_length=200)
    short_description = models.TextField()
    image = models.ImageField(upload_to='news/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Новость"
        verbose_name_plural = "Новости"


class Statistic(models.Model):
    # @cleanup <--- REMOVED
    number = models.IntegerField()
    description = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.number} - {self.description}"

    class Meta:
        verbose_name = "Статистика"
        verbose_name_plural = "Статистика"


class Partner(models.Model):
    # @cleanup <--- REMOVED
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='partners/')
    website_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Партнер"
        verbose_name_plural = "Партнеры"


class TeamMember(models.Model):
    # @cleanup <--- REMOVED
    full_name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='team/')

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Участник команды"
        verbose_name_plural = "Наша Команда"


class Testimonial(models.Model):
    # @cleanup <--- REMOVED
    text = models.TextField()
    author_name = models.CharField(max_length=100)
    author_position = models.CharField(max_length=100)
    author_photo = models.ImageField(upload_to='testimonials/')

    def __str__(self):
        return f"Отзыв от {self.author_name}"

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"


class GalleryImage(models.Model):
    # @cleanup <--- REMOVED
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='gallery/')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Фото в галерее"
        verbose_name_plural = "Фотогалерея"


class AboutSection(models.Model):
    # @cleanup <--- REMOVED
    title = models.CharField(max_length=200, default="China and Global Development Network")
    content = models.TextField()
    image1 = models.ImageField(upload_to='about_section/')
    image2 = models.ImageField(upload_to='about_section/')
    image3 = models.ImageField(upload_to='about_section/')

    def __str__(self):
        return "Секция 'О нас'"

    class Meta:
        verbose_name = "Секция 'О нас'"
        verbose_name_plural = "Секции 'О нас'"