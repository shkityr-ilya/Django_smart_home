from rest_framework.generics import RetrieveAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Sensor
from .serializers import MeasurementSerializer, SensorSerializer


# Работа с датчиком

class SensorAPIView(APIView):

    # получем список датчиков

    def get(self, request):
        sensors = Sensor.objects.all()
        serializer = SensorSerializer(sensors, many=True)
        return Response(serializer.data)

    # создаем датчик

    def post(self, request):
        serializer = SensorSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response({'Sensor': serializer.data})

    # изменить датчик

    def put(self, request, *args, **kwargs):
        pk = kwargs.get('pk')
        if not pk:
            return Response(f'Укажите № датчика')
        try:
            instance = Sensor.objects.get(pk=pk)
        except:
            return Response(f'Датчик с № {pk} не найден')
        serializer = SensorSerializer(data=request.data, instance=instance)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'Sensor': serializer.data})


class SensorInfoAPIView(RetrieveAPIView):  # RetrieveAPIView - получение информации по конкретной сущности

    # получаем информацию по конкретному датчику

    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer


# Работа с температурой

class MeasurementAddAPIView(APIView):

    # добавить измерение

    def post(self, request):
        serializer = MeasurementSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response({'MeasurementAdd': serializer.data})
