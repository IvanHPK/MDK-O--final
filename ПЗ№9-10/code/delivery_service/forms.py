from django import forms

from .models import Adres, Zakaz


class OrderFilterForm(forms.Form):
    q = forms.CharField(
        label='ФИО клиента', required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )
    status = forms.ChoiceField(
        label='Статус заказа', required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    unassigned = forms.BooleanField(
        label='Без назначенного курьера', required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
    )


class OrderForm(forms.ModelForm):
    gorod = forms.CharField(label='Город', max_length=100)
    ulica = forms.CharField(label='Улица', max_length=150)
    house = forms.CharField(label='Дом', max_length=20)
    apartamen = forms.CharField(label='Квартира', max_length=10, required=False)
    field_order = (
        'client', 'curier', 'address_otpravki', 'gorod', 'ulica', 'house',
        'apartamen', 'ves', 'summa', 'zakaz_status',
    )

    class Meta:
        model = Zakaz
        fields = ('client', 'curier', 'address_otpravki', 'ves', 'summa', 'zakaz_status')
        labels = {'address_otpravki': 'Адрес отправки'}
        widgets = {
            'ves': forms.NumberInput(attrs={'step': '0.01'}),
            'summa': forms.NumberInput(attrs={'step': '0.01'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name in ('client', 'address_otpravki', 'ves', 'summa', 'zakaz_status'):
            self.fields[name].required = True
        for field in self.fields.values():
            field.widget.attrs['class'] = (
                'form-select' if isinstance(field.widget, forms.Select) else 'form-control'
            )
        if self.instance.address_dostavki_id:
            address = self.instance.address_dostavki
            for name in ('gorod', 'ulica', 'house', 'apartamen'):
                self.initial.setdefault(name, getattr(address, name))

    def clean_ves(self):
        ves = self.cleaned_data['ves']
        if ves <= 0:
            raise forms.ValidationError('Вес должен быть больше нуля.')
        return ves

    def clean_summa(self):
        summa = self.cleaned_data['summa']
        if summa <= 0:
            raise forms.ValidationError('Сумма должна быть больше нуля.')
        return summa

    def save_address(self):
        address = self.instance.address_dostavki if self.instance.address_dostavki_id else Adres()
        address.gorod = self.cleaned_data['gorod']
        address.ulica = self.cleaned_data['ulica']
        address.house = self.cleaned_data['house']
        address.apartamen = self.cleaned_data['apartamen']
        address.save()
        self.instance.address_dostavki = address
