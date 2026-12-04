from django.contrib import admin, messages

from .models import (
    Adres,
    Client,
    Curier,
    CurierStatus,
    Zakaz,
    ZakazStatus,
)


admin.site.register([
    Client,
    CurierStatus,
    Curier,
    Adres,
    ZakazStatus,
])


@admin.register(Zakaz)
class ZakazAdmin(admin.ModelAdmin):
    list_display = ('id', 'client__fio', 'curier', 'zakaz_status', 'summa')
    list_filter = ('zakaz_status', 'curier')
    search_fields = ('client__fio', 'curier__fio', 'address_otpravki')
    ordering = ('-id',)
    list_select_related = ('client', 'curier', 'zakaz_status')
    readonly_fields = ('id',)
    fieldsets = (
        ('Заказ', {'fields': ('id', 'zakaz_status', 'ves', 'summa')}),
        ('Участники', {'fields': ('client', 'curier')}),
        ('Доставка', {'fields': ('address_otpravki', 'address_dostavki')}),
    )
    actions = ('mark_delivered',)

    @admin.action(description='Отметить как доставленные', permissions=['change'])
    def mark_delivered(self, request, queryset):
        try:
            status = ZakazStatus.objects.get(name='Доставлен')
        except (ZakazStatus.DoesNotExist, ZakazStatus.MultipleObjectsReturned):
            self.message_user(
                request, 'В справочнике должна быть одна запись «Доставлен».',
                messages.ERROR,
            )
            return
        count = queryset.update(zakaz_status=status)
        self.message_user(request, f'Обновлено заказов: {count}.', messages.SUCCESS)
