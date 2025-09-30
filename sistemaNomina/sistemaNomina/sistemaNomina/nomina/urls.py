from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # CRUD de empleados
    path('empleados/', views.empleado_list, name='empleado_list'),
    path('empleados/nuevo/', views.empleado_create, name='empleado_create'),
    path('empleados/<int:pk>/editar/', views.empleado_update, name='empleado_update'),
    path('empleados/<int:pk>/eliminar/', views.empleado_delete, name='empleado_delete'),

    # CRUD de nóminas
    path('nominas/', views.nomina_list, name='nomina_list'),
    path('nominas/nueva/', views.nomina_create, name='nomina_create'),
    path('nominas/<int:pk>/', views.nomina_detail, name='nomina_detail'),
    path('nominas/<int:pk>/eliminar/', views.nomina_delete, name='nomina_delete'),
]
