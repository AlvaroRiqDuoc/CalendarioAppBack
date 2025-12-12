from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Evento
from .serializers import EventoSerializer
from django.contrib.auth.models import User
import time


@api_view(['GET'])
def eventos_por_fecha(request):
    fecha = request.query_params.get('fecha', None)
    time.sleep(1)

    if not fecha:
        return Response(
            {'error': 'Debes enviar el parámetro fecha (YYYY-MM-DD)'},
            status=status.HTTP_400_BAD_REQUEST
        )

    eventos = Evento.objects.filter(fecha=fecha)
    serializer = EventoSerializer(eventos, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def eventos_por_usuario_y_fecha(request):
    usuario_id = request.query_params.get('usuario_id')
    fecha = request.query_params.get('fecha')
    time.sleep(1)

    # Validación básica
    if not usuario_id or not fecha:
        return Response(
            {"error": "Debes enviar usuario_id y fecha (YYYY-MM-DD)"},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Filtrado
    eventos = Evento.objects.filter(usuario_id=usuario_id, fecha=fecha)
    serializer = EventoSerializer(eventos, many=True)

    return Response(serializer.data)

# CREATE
@api_view(['POST'])
def crear_evento(request):
    usuario_id = request.data.get("usuario_id")

    try:
        usuario = User.objects.get(id=usuario_id)
    except User.DoesNotExist:
        return Response({"error": "Usuario no existe"}, status=status.HTTP_400_BAD_REQUEST)

    serializer = EventoSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(usuario=usuario)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# UPDATE
@api_view(['PUT', 'PATCH'])
def actualizar_evento(request, pk):
    try:
        evento = Evento.objects.get(pk=pk)
    except Evento.DoesNotExist:
        return Response({'error': 'Evento no encontrado'}, status=status.HTTP_404_NOT_FOUND)

    serializer = EventoSerializer(evento, data=request.data, partial=(request.method == 'PATCH'))
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# DELETE
@api_view(['DELETE'])
def eliminar_evento(request, pk):
    try:
        evento = Evento.objects.get(pk=pk)
    except Evento.DoesNotExist:
        return Response({'error': False}, status=status.HTTP_404_NOT_FOUND)

    evento.delete()
    return Response({"response": True})