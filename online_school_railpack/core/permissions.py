from rest_framework.permissions import BasePermission, SAFE_METHODS
class IsAuthenticatedAndTeacher(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and getattr(request.user,'role',None)=='TEACHER')
class IsTeacherOwnerOrAdmin(BasePermission):
    def has_object_permission(self, request, view, obj):
        u=request.user
        if not u or not u.is_authenticated: return False
        if getattr(u,'role',None)=='ADMIN' or u.is_staff: return True
        return getattr(u,'role',None)=='TEACHER' and getattr(obj,'teacher',None)==u
    def has_permission(self, request, view):
        return True if request.method in SAFE_METHODS else bool(request.user and request.user.is_authenticated)
