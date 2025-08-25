from django.urls import path
from .views import SummaryMetricsView, SalesTrendView
urlpatterns=[path('summary/', SummaryMetricsView.as_view()), path('sales-trend/', SalesTrendView.as_view())]
