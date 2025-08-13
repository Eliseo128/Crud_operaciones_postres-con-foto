from django.urls import path
from . import views

urlpatterns = [
    path('', views.listado_postres, name='listado_postres'),
    path('crear/', views.crear_postre, name='crear_postre'),
    path('detalle/<int:id>/', views.detalle_postre, name='detalle_postre'),
    path('actualizar/<int:id>/', views.actualizar_postre, name='actualizar_postre'),
    path('eliminar/<int:id>/', views.eliminar_postre, name='eliminar_postre'),
]