from django.urls import path
from interface import views

urlpatterns = [



    path('', views.home, name='home'),
    path('add-rule/', views.add_rule_form, name='add_rule'),
    path('del-rule/', views.del_rule_form, name='del_rule'),
    path('list-rules/', views.list_rules, name='list_rules'),
    path('reset/', views.reset_firewall, name='reset'),
    path('save/', views.save_rules, name='save'),
    path('restore/', views.restore_rules, name='restore'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
