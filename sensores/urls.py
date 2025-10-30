"""
URL configuration for setup project.

The urlpatterns list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views
from sensores.views import MotorListView, MotorUpdateView, MotorDeleteView, MotorCreateView, SensorListView, SensorUpdateView, SensorDeleteView, SensorCreateView, SensorMotorListView, SensorMotorCreateView, SensorMotorDeleteView, SensorMotorUpdateView, DadosSensorListView, DadosSensorCreateView, DadosSensorUpdateView, DadosSensorDeleteView
from django.contrib import admin

urlpatterns = [
    path('motores/', MotorListView.as_view(), name='motor_list'),
    path('motores/novo/', MotorCreateView.as_view(), name='motor_create'),
    path('motores/<int:pk>/editar/', MotorUpdateView.as_view(), name='motor_update'),
    path('motores/<int:pk>/deletar/', MotorDeleteView.as_view(), name='motor_delete'),
    #views de sensor
    path('sensores/', SensorListView.as_view(), name='sensor_list'),
    path('sensores/novo/', SensorCreateView.as_view(), name='sensor_create'),
    path('sensores/<int:pk>/editar/', SensorUpdateView.as_view(), name='sensor_update'),
    path('sensores/<int:pk>/deletar/', SensorDeleteView.as_view(), name='sensor_delete'),
    #views de sensor motor
    path('sensores_motores/', SensorMotorListView.as_view(), name='sensor_motor_list'),
    path('sensores_motores/novo/', SensorMotorCreateView.as_view(), name='sensor_motor_create'),
    path('sensores_motores/<int:pk>/editar/', SensorMotorUpdateView.as_view(), name='sensor_motor_update'),
    path('sensores_motores/<int:pk>/deletar/', SensorMotorDeleteView.as_view(), name='sensor_motor_delete'),
    #views de dados sensor
    path('dados_sensores/', DadosSensorListView.as_view(), name='dados_sensor_list'),
    path('dados_sensores/novo/', DadosSensorCreateView.as_view(), name='dados_sensor_create'),
    path('dados_sensores/<int:pk>/editar/', DadosSensorUpdateView.as_view(), name='dados_sensor_update'),
    path('dados_sensores/<int:pk>/deletar/', DadosSensorDeleteView.as_view(), name='dados_sensor_delete'),
    
]