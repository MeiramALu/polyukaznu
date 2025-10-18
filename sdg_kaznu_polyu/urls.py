from django.contrib import admin
from django.urls import path, include # Убедитесь, что 'include' импортирован
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns

# URL-адреса, которые НЕ будут иметь языкового префикса (например, /admin/)
urlpatterns = [
    path('admin/', admin.site.urls),
    # --- ВОТ ИСПРАВЛЕНИЕ ---
    # Добавляем стандартный путь для переключателя языков Django
    path('i18n/', include('django.conf.urls.i18n')),
    path('', include('core.urls')),
]

# URL-адреса, которые БУДУТ иметь языковой префикс (например, /ru/, /en/)
urlpatterns += i18n_patterns(
    path('', include('pages.urls')),
)

# Это нужно для отображения картинок (логотипов, фото) в режиме разработки
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

