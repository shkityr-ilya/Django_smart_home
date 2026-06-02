from django.urls import path

from .views import SensorAPIView, MeasurementAddAPIView, SensorInfoAPIView

urlpatterns = [
    path('sensors/', SensorAPIView.as_view(), name='sensors_list'),                     # список дтчиков
    path('sensor_update/<int:pk>/', SensorAPIView.as_view(), name='sensor_update_pk'),  # изменение датчика по <pk>
    path('sensors/info/<int:pk>', SensorInfoAPIView.as_view(), name='sensors_info'),    # получаем инфу по конкретному датчику
    path('measurement/', MeasurementAddAPIView.as_view(), name='measurement_add'),      # добавить измерения
]
