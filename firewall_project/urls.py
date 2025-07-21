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

    path('logs/', views.logs_page, name='logs_page'),
    path('get-logs/', views.get_logs, name='get_logs'),

    
    path('logs-chart/', views.logs_chart, name='logs_chart'),
    path('logs-chart/data/', views.logs_chart_data, name='logs_chart_data'),
    

]
