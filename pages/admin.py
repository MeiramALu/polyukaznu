from django.contrib import admin
from .models import News, Statistic, Partner, TeamMember, Testimonial, GalleryImage, AboutSection
# NOTE: Я добавил AboutSection, если вы планируете ее регистрировать.

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title',)

@admin.register(Statistic)
class StatisticAdmin(admin.ModelAdmin):
    list_display = ('description', 'number')

@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ('name', 'website_url')

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'position')

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('author_name', 'author_position')

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    # Исправлено: удалено несуществующее поле 'category'
    list_display = ('title',)

# Добавим регистрацию последней модели для полноты
# @admin.register(AboutSection)
# class AboutSectionAdmin(admin.ModelAdmin):
#     list_display = ('title',)
#     # Чтобы предотвратить создание нескольких секций "О нас",
#     # можно отключить кнопку "Добавить"
#     def has_add_permission(self, request):
#         return not AboutSection.objects.exists()