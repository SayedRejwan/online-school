from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser
from django.utils import timezone
from django.db.models import Count, Sum
from django.db.models.functions import TruncDay
from orders.models import Order
class SummaryMetricsView(APIView):
    permission_classes=[IsAdminUser]
    def get(self, request):
        now=timezone.now(); last7=now-timezone.timedelta(days=7); last30=now-timezone.timedelta(days=30)
        purchases={'last_7_days': Order.objects.filter(paid_at__gte=last7).count(), 'last_30_days': Order.objects.filter(paid_at__gte=last30).count()}
        top_courses=Order.objects.values('course__title').annotate(count=Count('id')).order_by('-count')[:5]
        top_students=Order.objects.values('student__username').annotate(count=Count('id'), total=Sum('amount')).order_by('-count')[:5]
        cm_start=now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        pm_end=cm_start-timezone.timedelta(seconds=1)
        pm_start=pm_end.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        sales={'current_month_total': float(Order.objects.filter(paid_at__gte=cm_start).aggregate(Sum('amount'))['amount__sum'] or 0),
               'previous_month_total': float(Order.objects.filter(paid_at__gte=pm_start, paid_at__lte=pm_end).aggregate(Sum('amount'))['amount__sum'] or 0)}
        return Response({'purchases': purchases, 'top_courses': list(top_courses), 'top_students': list(top_students), 'sales': sales})
class SalesTrendView(APIView):
    permission_classes=[IsAdminUser]
    def get(self, request):
        days=int(request.query_params.get('days',30)); now=timezone.now(); start=now-timezone.timedelta(days=days)
        qs=(Order.objects.filter(paid_at__gte=start).annotate(day=TruncDay('paid_at')).values('day').order_by('day').annotate(total=Sum('amount')))
        data=[{'date': x['day'].date().isoformat(), 'total': float(x['total'])} for x in qs]
        return Response({'series': data})
