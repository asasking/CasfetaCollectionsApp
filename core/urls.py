from django.urls import path
from . import views

urlpatterns = [
    path('add-branches/', views.add_casfeta_branches, name='add_casfeta_branches'),
    path('api/districts/<int:region_id>/', views.get_districts_by_region, name='get_districts_by_region'),
    path('api/branches/<int:district_id>/', views.get_casfeta_branches_by_district, name='get_casfeta_branches_by_district'),
]
