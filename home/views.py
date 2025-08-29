from django.conf import settings
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.core.mail import EmailMessage
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.template.loader import render_to_string
from django.views import View
from django.utils.translation import activate, get_language, deactivate


from home.forms import LoginForm, RegisterForm

# Traduccion


class HomeView(View):
    def get(self, request):
        return render(request, 'index.html')
        
class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('login')
    

class RegisterView(View):
    def get(self, request):
        form = RegisterForm()
        return render(
            request,
            'accounts/register.html',
            {"form" : form }
        )

    def post(self, request):
        form = RegisterForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data["username"])
            user= User.objects.create_user(
                username=form.cleaned_data["username"],
                password=form.cleaned_data['password1'],
                email=form.cleaned_data['email']
            )

            messages.success(
                request,
                "Usuario registrado correctamente"
            )

            try:
                subject = 'Bienvenido al sistema'
                menssage =render_to_string(
                    'emails/welcome.html', 
                    {"email": user.email,}
                    )

                email = EmailMessage(
                    subject= subject,
                    body= menssage,
                    from_email=settings.EMAIL_HOST_USER,
                )

                email.content_subtype = 'html'  # Para enviar el mensaje como HTML
                email.send(
                    fail_silently=False
                )
            except Exception as e:
                messages.error(
                    request,
                    "Error al enviar el correo de bienvenida"
                )
                print(e)

        return render(
            request,
            'accounts/register.html',
            {"form" : form }
        )


class LoginView(View):
    def get(self, request):
        form = LoginForm()
        return render(
            request,
            'accounts/login.html',
            {"form": form}
        )

    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(
                request, 
                username=username, 
                password=password
            )

            if user is not None: 
                login(request, user)
                messages.success(request, "Sesion iniciada")
                return redirect("index")
            else:
                messages.error(request, "El usuario o contraseña no coinciden")
                
        return render(
            request, 
            "accounts/login.html", 
            {'form': form}
        ) 