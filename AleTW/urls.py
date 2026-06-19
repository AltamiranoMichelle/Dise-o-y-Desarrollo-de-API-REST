from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from adminAle import views

router = DefaultRouter()
router.register(r'generos', views.GeneroViewSet)
router.register(r'artistas', views.ArtistaViewSet)
router.register(r'albumes', views.AlbumViewSet)
router.register(r'canciones', views.CancionViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]