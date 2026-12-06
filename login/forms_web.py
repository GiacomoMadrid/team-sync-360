from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError


Usuario = get_user_model()


class RegistroForm(forms.Form):
    email = forms.EmailField(
        label="Correo electrónico",
        max_length=254,
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "usuario@correo.com",
            "autocomplete": "email",
        }),
    )
    nombres = forms.CharField(
        label="Nombres",
        max_length=150,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Tus nombres",
            "autocomplete": "given-name",
        }),
    )
    apellido_p = forms.CharField(
        label="Apellido paterno",
        max_length=150,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Apellido paterno",
            "autocomplete": "family-name",
        }),
    )
    apellido_m = forms.CharField(
        label="Apellido materno",
        max_length=150,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Apellido materno",
        }),
    )
    password1 = forms.CharField(
        label="Contraseña",
        strip=False,
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Crea una contraseña",
            "autocomplete": "new-password",
        }),
    )
    password2 = forms.CharField(
        label="Confirmar contraseña",
        strip=False,
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Repite tu contraseña",
            "autocomplete": "new-password",
        }),
    )
    acepta_datos = forms.BooleanField(
        required=True,
        error_messages={
            "required": "Debes aceptar los términos sobre el tratamiento de datos para registrarte."
        },
        widget=forms.CheckboxInput(attrs={"class": "consent-checkbox"}),
    )

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if Usuario.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Ya existe una cuenta registrada con este correo.")
        return email

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")

        if password1 and password2 and password1 != password2:
            self.add_error("password2", "Las contraseñas no coinciden.")

        if password1:
            try:
                validate_password(password1)
            except ValidationError as error:
                self.add_error("password1", error)

        return cleaned_data

    def crear_usuario(self):
        if not self.is_valid():
            raise ValueError("No se puede crear el usuario con un formulario inválido.")

        return Usuario.objects.create_user(
            email=self.cleaned_data["email"],
            password=self.cleaned_data["password1"],
            nombres=self.cleaned_data["nombres"].strip(),
            apellido_p=self.cleaned_data["apellido_p"].strip(),
            apellido_m=self.cleaned_data["apellido_m"].strip(),
        )
