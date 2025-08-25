from rest_framework import serializers
from .models import Order
from courses.models import Course
class OrderCreateSerializer(serializers.ModelSerializer):
    course_id=serializers.PrimaryKeyRelatedField(source='course', queryset=Course.objects.all(), write_only=True)
    class Meta: model=Order; fields=['id','course_id','amount','status','paid_at']; read_only_fields=['amount','status','paid_at']
    def create(self, vd):
        student=self.context['request'].user; course=vd['course']
        return Order.objects.create(student=student, course=course, amount=course.price, status=Order.Status.PAID)
class OrderSerializer(serializers.ModelSerializer):
    course_title=serializers.CharField(source='course.title', read_only=True)
    class Meta: model=Order; fields=['id','course_title','amount','status','paid_at']
