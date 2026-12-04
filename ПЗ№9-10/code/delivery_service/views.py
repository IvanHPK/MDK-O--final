from django.contrib import messages
from django.db import transaction
from django.db.models import Count
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .forms import OrderFilterForm, OrderForm
from .models import Client, Curier, Zakaz, ZakazStatus


def home(request):
    orders = Zakaz.objects.select_related('client').order_by('-id')[:3]

    return render(
        request,
        'delivery_service/home.html',
        {'orders': orders}
    )


def stats(request):
    statuses = ZakazStatus.objects.annotate(
        order_count=Count('zakaz')
    )

    return render(request, 'delivery_service/stats.html', {
        'statuses': statuses,
        'clients_count': Client.objects.count(),
        'couriers_count': Curier.objects.count(),
        'without_status': Zakaz.objects.filter(
            zakaz_status__isnull=True
        ).count(),
    })


class OrderListView(ListView):
    model = Zakaz
    template_name = 'delivery_service/order_list.html'
    context_object_name = 'orders'
    paginate_by = 9
    ordering = ['id']

    def get_queryset(self):
        qs = super().get_queryset().select_related(
            'client',
            'curier',
            'zakaz_status',
            'address_dostavki'
        )

        q = self.request.GET.get('q', '').strip()
        status_name = self.request.GET.get('status', '')

        if q:
            qs = qs.filter(client__fio__icontains=q)

        if status_name:
            qs = qs.filter(zakaz_status__name=status_name)

        if self.request.GET.get('unassigned') == 'on':
            qs = qs.filter(curier__isnull=True)

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        form = OrderFilterForm(self.request.GET or None)
        form.fields['status'].choices = [('', 'Все статусы')] + [
            (status.name, status.name) for status in ZakazStatus.objects.all() if status.name
        ]
        context['filter_form'] = form
        context['search_query'] = self.request.GET.get('q', '')
        context['selected_status'] = self.request.GET.get('status', '')
        context['unassigned'] = self.request.GET.get('unassigned', '')

        return context


class OrderDetailView(DetailView):
    model = Zakaz
    template_name = 'delivery_service/order_detail.html'
    context_object_name = 'order'

    def get_queryset(self):
        return super().get_queryset().select_related(
            'client',
            'curier',
            'zakaz_status',
            'address_dostavki'
        ).prefetch_related('client__zakaz_set')


class OrderCreateView(CreateView):
    model = Zakaz
    form_class = OrderForm
    template_name = 'delivery_service/order_form.html'
    success_url = reverse_lazy('delivery_service:order_list')

    def form_valid(self, form):
        with transaction.atomic():
            form.save_address()
            response = super().form_valid(form)
        messages.success(self.request, 'Заказ создан.')
        return response


class OrderUpdateView(UpdateView):
    model = Zakaz
    form_class = OrderForm
    template_name = 'delivery_service/order_form.html'
    success_url = reverse_lazy('delivery_service:order_list')

    def form_valid(self, form):
        with transaction.atomic():
            form.save_address()
            response = super().form_valid(form)
        messages.success(self.request, 'Заказ обновлён.')
        return response


class OrderDeleteView(DeleteView):
    model = Zakaz
    template_name = 'delivery_service/order_confirm_delete.html'
    context_object_name = 'order'
    success_url = reverse_lazy('delivery_service:order_list')
    http_method_names = ['get', 'post', 'head', 'options']

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Заказ удалён.')
        return response
