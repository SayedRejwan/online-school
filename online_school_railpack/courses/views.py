from rest_framework import viewsets, permissions, decorators, response
from rest_framework.permissions import AllowAny
from .models import Department, Course
from .serializers import DepartmentSerializer, CourseSerializer
from .filters import CourseFilter
from core.permissions import IsAuthenticatedAndTeacher, IsTeacherOwnerOrAdmin
class DepartmentViewSet(viewsets.ReadOnlyModelViewSet):
    queryset=Department.objects.all().order_by('name'); serializer_class=DepartmentSerializer; permission_classes=[AllowAny]
class CourseViewSet(viewsets.ModelViewSet):
    queryset=Course.objects.select_related('department','teacher').all().order_by('-created_at')
    serializer_class=CourseSerializer; filterset_class=CourseFilter
    search_fields=['title','description']; ordering_fields=['created_at','price','title']
    def get_permissions(self):
        if self.action in ['list','retrieve']: return [permissions.AllowAny()]
        if self.action=='create': return [IsAuthenticatedAndTeacher()]
        if self.action in ['update','partial_update','destroy']: return [IsTeacherOwnerOrAdmin()]
        if self.action=='mine': return [IsAuthenticatedAndTeacher()]
        return [permissions.IsAuthenticated()]
    def get_queryset(self):
        qs=super().get_queryset()
        if self.action=='list': return qs.filter(status=Course.Status.PUBLISHED)
        return qs
    def perform_create(self, serializer): serializer.save(teacher=self.request.user)
    @decorators.action(detail=False, methods=['get'])
    def mine(self, request):
        qs=Course.objects.filter(teacher=request.user).order_by('-created_at')
        page=self.paginate_queryset(qs)
        if page is not None:
            ser=self.get_serializer(page, many=True); return self.get_paginated_response(ser.data)
        ser=self.get_serializer(qs, many=True); return response.Response(ser.data)
