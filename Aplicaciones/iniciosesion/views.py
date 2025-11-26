from django.shortcuts import render
from django.contrib.auth.decorators import user_passes_test

# Create your views here.
def es_admin_o_superusuario(user):
    return user.is_authenticated and (user.is_staff or user.is_superuser)

@user_passes_test(es_admin_o_superusuario)
def panel_admin(request):
    return render(request, 'dashboard/panel_admin.html')