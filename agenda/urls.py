from django.urls import path
from . import views

urlpatterns = [
    path('', views.crear_evento, name='crear_evento'),
    path('<int:pk>/', views.actualizar_evento, name='actualizar_evento'),
    path('<int:pk>/eliminar/', views.eliminar_evento, name='eliminar_evento'),
    path('filtrar/', views.eventos_por_usuario_y_fecha),
]