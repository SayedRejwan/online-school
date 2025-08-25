from django.contrib import admin
from django.urls import path, include, re_path
from django.http import JsonResponse
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
def home(_): return JsonResponse({'project':'Online School','docs':{'swagger':'/swagger/','redoc':'/redoc/'}})
schema_view = get_schema_view(openapi.Info(title='Online School API', default_version='v1', description='Auth, Courses, Orders, Admin metrics'), public=True, permission_classes=[permissions.AllowAny])
urlpatterns = [path('', home), path('admin/', admin.site.urls), path('api/auth/', include('users.urls')), path('api/', include('courses.urls')), path('api/', include('orders.urls')), path('api/admin/metrics/', include('admin_dashboard.urls')),
re_path(r'^swagger(?P<format>\.json|\.yaml)$', schema_view.without_ui(cache_timeout=0)), path('swagger/', schema_view.with_ui('swagger', cache_timeout=0)), path('redoc/', schema_view.with_ui('redoc', cache_timeout=0))]
