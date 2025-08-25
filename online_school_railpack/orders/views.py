from rest_framework import viewsets, permissions, decorators, response, status
from .models import Order
from .serializers import OrderCreateSerializer, OrderSerializer
class OrderViewSet(viewsets.GenericViewSet):
    queryset=Order.objects.select_related('course','student').all().order_by('-paid_at')
    def get_permissions(self): return [permissions.IsAuthenticated()]
    def get_serializer_class(self): return OrderCreateSerializer if self.action=='create' else OrderSerializer
    def create(self, request):
        ser=self.get_serializer(data=request.data); ser.is_valid(raise_exception=True); order=ser.save()
        return response.Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
    @decorators.action(detail=False, methods=['get'])
    def mine(self, request):
        orders=Order.objects.filter(student=request.user).order_by('-paid_at')
        page=self.paginate_queryset(orders)
        if page is not None: return self.get_paginated_response(OrderSerializer(page, many=True).data)
        return response.Response(OrderSerializer(orders, many=True).data)
