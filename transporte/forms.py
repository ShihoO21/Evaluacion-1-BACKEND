
from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import (
    Usuario,
    Conductor,
    Vehiculo,
    Ruta,
    Viaje,
    HistorialEstadoViaje,
    Incidencia,
)


# Estilos generales de los formularios
class EstiloFormulario:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for campo in self.fields.values():
            if isinstance(campo.widget, forms.CheckboxInput):
                campo.widget.attrs['class'] = 'form-check-input'

            elif isinstance(campo.widget, forms.Select):
                campo.widget.attrs['class'] = 'form-select'

            else:
                campo.widget.attrs['class'] = 'form-control'


# FORMULARIO CREAR USUARIO
class UsuarioForm(EstiloFormulario, UserCreationForm):

    class Meta:
        model = Usuario
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'telefono',
            'rol',
            'is_active',
        ]

        widgets = {
            'username': forms.TextInput(attrs={
                'placeholder': 'Nombre de usuario'
            }),
            'first_name': forms.TextInput(attrs={
                'placeholder': 'Nombres'
            }),
            'last_name': forms.TextInput(attrs={
                'placeholder': 'Apellidos'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'correo@ejemplo.cl'
            }),
            'telefono': forms.TextInput(attrs={
                'placeholder': '+56912345678'
            }),
            'rol': forms.Select(),
            'is_active': forms.CheckboxInput(),
        }


# FORMULARIO MODIFICAR USUARIO
class UsuarioUpdateForm(EstiloFormulario, forms.ModelForm):

    class Meta:
        model = Usuario
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'telefono',
            'rol',
            'is_active',
        ]

        widgets = {
            'username': forms.TextInput(attrs={
                'placeholder': 'Nombre de usuario'
            }),
            'first_name': forms.TextInput(attrs={
                'placeholder': 'Nombres'
            }),
            'last_name': forms.TextInput(attrs={
                'placeholder': 'Apellidos'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'correo@ejemplo.cl'
            }),
            'telefono': forms.TextInput(attrs={
                'placeholder': '+56912345678'
            }),
            'rol': forms.Select(),
            'is_active': forms.CheckboxInput(),
        }


# FORMULARIO CONDUCTOR
class ConductorForm(EstiloFormulario, forms.ModelForm):

    class Meta:
        model = Conductor
        fields = [
            'usuario',
            'nombre',
            'rut',
            'numero_licencia',
            'vencimiento_licencia',
            'activo',
        ]

        widgets = {
            'usuario': forms.Select(),
            'nombre': forms.TextInput(attrs={
                'placeholder': 'Nombre completo'
            }),
            'rut': forms.TextInput(attrs={
                'placeholder': '12345678-9'
            }),
            'numero_licencia': forms.TextInput(attrs={
                'placeholder': 'Número de licencia'
            }),
            'vencimiento_licencia': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date'}
            ),
            'activo': forms.CheckboxInput(),
        }


# FORMULARIO VEHICULO
class VehiculoForm(EstiloFormulario, forms.ModelForm):

    class Meta:
        model = Vehiculo
        fields = [
            'patente',
            'marca',
            'modelo',
            'capacidad',
            'estado',
            'activo',
        ]

        widgets = {
            'patente': forms.TextInput(attrs={
                'placeholder': 'ABCD12'
            }),
            'marca': forms.TextInput(attrs={
                'placeholder': 'Marca del vehículo'
            }),
            'modelo': forms.TextInput(attrs={
                'placeholder': 'Modelo del vehículo'
            }),
            'capacidad': forms.NumberInput(attrs={
                'placeholder': 'Capacidad de pasajeros',
                'min': 0
            }),
            'estado': forms.Select(),
            'activo': forms.CheckboxInput(),
        }


# FORMULARIO RUTA
class RutaForm(EstiloFormulario, forms.ModelForm):

    class Meta:
        model = Ruta
        fields = [
            'nombre',
            'origen',
            'destino',
            'distancia_km',
            'duracion_estimada_min',
            'publica',
            'activa',
        ]

        widgets = {
            'nombre': forms.TextInput(attrs={
                'placeholder': 'Nombre de la ruta'
            }),
            'origen': forms.TextInput(attrs={
                'placeholder': 'Ciudad de origen'
            }),
            'destino': forms.TextInput(attrs={
                'placeholder': 'Ciudad de destino'
            }),
            'distancia_km': forms.NumberInput(attrs={
                'placeholder': 'Distancia en kilómetros',
                'min': 0,
                'step': '0.01'
            }),
            'duracion_estimada_min': forms.NumberInput(attrs={
                'placeholder': 'Duración en minutos',
                'min': 0
            }),
            'publica': forms.CheckboxInput(),
            'activa': forms.CheckboxInput(),
        }


# FORMULARIO VIAJE
class ViajeForm(EstiloFormulario, forms.ModelForm):

    class Meta:
        model = Viaje
        fields = [
            'ruta',
            'vehiculo',
            'conductor',
            'fecha_salida',
            'fecha_llegada',
            'pasajeros',
            'estado',
        ]

        widgets = {
            'ruta': forms.Select(),
            'vehiculo': forms.Select(),
            'conductor': forms.Select(),
            'fecha_salida': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={'type': 'datetime-local'}
            ),
            'fecha_llegada': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={'type': 'datetime-local'}
            ),
            'pasajeros': forms.NumberInput(attrs={
                'placeholder': 'Cantidad de pasajeros',
                'min': 0
            }),
            'estado': forms.Select(),
        }

    def clean(self):
        datos = super().clean()

        salida = datos.get('fecha_salida')
        llegada = datos.get('fecha_llegada')
        vehiculo = datos.get('vehiculo')
        pasajeros = datos.get('pasajeros')

        if salida and llegada and llegada < salida:
            self.add_error(
                'fecha_llegada',
                'La llegada no puede ser anterior a la salida.'
            )

        if vehiculo and pasajeros is not None:
            if pasajeros > vehiculo.capacidad:
                self.add_error(
                    'pasajeros',
                    'La cantidad supera la capacidad del vehículo.'
                )

        return datos


# FORMULARIO HISTORIAL DE VIAJE
class HistorialEstadoViajeForm(EstiloFormulario, forms.ModelForm):

    class Meta:
        model = HistorialEstadoViaje
        fields = [
            'viaje',
            'estado_anterior',
            'estado_nuevo',
            'observacion',
        ]

        widgets = {
            'viaje': forms.Select(),
            'estado_anterior': forms.Select(
                choices=Viaje.Estado.choices
            ),
            'estado_nuevo': forms.Select(
                choices=Viaje.Estado.choices
            ),
            'observacion': forms.Textarea(attrs={
                'placeholder': 'Observaciones del cambio de estado',
                'rows': 4
            }),
        }


# FORMULARIO INCIDENCIA
class IncidenciaForm(EstiloFormulario, forms.ModelForm):

    class Meta:
        model = Incidencia
        fields = [
            'viaje',
            'tipo',
            'descripcion',
            'resuelta',
            'fecha',
        ]

        widgets = {
            'viaje': forms.Select(),
            'tipo': forms.Select(),
            'descripcion': forms.Textarea(attrs={
                'placeholder': 'Descripción de la incidencia',
                'rows': 4
            }),
            'resuelta': forms.CheckboxInput(),
            'fecha': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={'type': 'datetime-local'}
            ),
        }
