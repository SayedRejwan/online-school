from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import send_mail
from django.conf import settings
from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer
User=get_user_model()
class RegisterView(generics.CreateAPIView):
    queryset=User.objects.all(); serializer_class=RegisterSerializer; permission_classes=[permissions.AllowAny]
    def perform_create(self, serializer):
        user=serializer.save(); uid=urlsafe_base64_encode(force_bytes(user.pk)); token=default_token_generator.make_token(user)
        verify_url=self.request.build_absolute_uri(f"/api/auth/verify-email/?uid={uid}&token={token}")
        send_mail('Verify your Online School account', f'Hello {user.username}\n\nVerify: {verify_url}', settings.DEFAULT_FROM_EMAIL, [user.email], fail_silently=True)
class VerifyEmailView(APIView):
    permission_classes=[permissions.AllowAny]
    def get(self, request):
        uidb64=request.query_params.get('uid'); token=request.query_params.get('token')
        if not uidb64 or not token: return Response({'detail':'uid and token are required'}, status=400)
        try:
            uid=force_str(urlsafe_base64_decode(uidb64)); user=User.objects.get(pk=uid)
        except Exception:
            return Response({'detail':'Invalid link'}, status=400)
        if default_token_generator.check_token(user, token):
            user.is_active=True; user.save(update_fields=['is_active']); return Response({'detail':'Email verified. You can now log in.'})
        return Response({'detail':'Invalid or expired token'}, status=400)
class LogoutView(APIView):
    permission_classes=[permissions.IsAuthenticated]
    def post(self, request):
        refresh=request.data.get('refresh');
        if not refresh: return Response({'detail':'refresh token is required'}, status=400)
        try:
            from rest_framework_simplejwt.tokens import RefreshToken as RT
            RT(refresh).blacklist(); return Response({'detail':'Logged out.'})
        except Exception:
            return Response({'detail':'Invalid token'}, status=400)
