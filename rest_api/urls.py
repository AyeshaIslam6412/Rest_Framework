from django.urls import path
from .views import get_data,StudentList,StudentListGenerics,StudentRetUpDesGenric

urlpatterns = [
   # path("show/",get_data), 
   # path("show/",StudentList.as_view()), 
   path("show/",StudentListGenerics.as_view()), 
   path("show/<int:pk>/",StudentRetUpDesGenric.as_view()), 
]
