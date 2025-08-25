from rest_framework import serializers
from .models import Department, Course
class DepartmentSerializer(serializers.ModelSerializer):
    class Meta: model=Department; fields=['id','name','slug']
class CourseSerializer(serializers.ModelSerializer):
    department=DepartmentSerializer(read_only=True)
    department_id=serializers.PrimaryKeyRelatedField(source='department', queryset=Department.objects.all(), write_only=True)
    class Meta:
        model=Course
        fields=['id','title','slug','description','department','department_id','teacher','price','status','created_at','updated_at']
        read_only_fields=['slug','teacher','created_at','updated_at']
    def validate(self, attrs):
        price=attrs.get('price', getattr(self.instance,'price',0))
        if price is not None and price<0: raise serializers.ValidationError({'price':'Price must be >= 0'})
        return attrs
