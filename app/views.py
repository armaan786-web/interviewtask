from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q

# Create your views here.

from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from .models import EmergencyContact
from .serializers import EmergencyContactSerializer
from django.core.paginator import Paginator

class StandardPagination(PageNumberPagination):
    page_size = 5



class EmergencyContactViewSet(viewsets.ModelViewSet):
    queryset = EmergencyContact.objects.all().order_by('-id')
    serializer_class = EmergencyContactSerializer
    pagination_class = StandardPagination



def contact_list(request):
    contact_list = EmergencyContact.objects.all().order_by('-id')

    # Search
    search_query = request.GET.get('q', '')
    if search_query:
        contact_list = contact_list.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(mobile_number__icontains=search_query)
        )

    # Filter
    status_filter = request.GET.get('status', '')
    if status_filter:
        contact_list = contact_list.filter(status=status_filter)

    paginator = Paginator(contact_list, 5)  # 5 records per page
    page_number = request.GET.get('page')
    contacts = paginator.get_page(page_number)

    context = {
        'contacts': contacts,
        'search_query': search_query,
        'status_filter': status_filter
    }

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return render(request, 'app/includes/contact_list_partial.html', context)

    return render(request, 'app/list.html', context)
    

def add_contact(request):
    if request.method == 'POST':
        EmergencyContact.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            email=request.POST.get('email'),
            country_code=request.POST.get('country_code'),
            mobile_number=request.POST.get('mobile_number'),
            event_notification=request.POST.get('event_notification', 'ALL'),
            sos='sos' in request.POST,
            emergency_911='emergency_911' in request.POST,
            timer='timer' in request.POST,
            safe_walk='safe_walk' in request.POST,
            status=request.POST.get('status', 'ACTIVE'),
        )
        return redirect('contact_list')

    return render(request, 'app/form.html')


def edit_contact(request, id):
    contact = get_object_or_404(EmergencyContact, id=id)

    if request.method == 'POST':
        contact.first_name = request.POST.get('first_name')
        contact.last_name = request.POST.get('last_name')
        contact.email = request.POST.get('email')
        contact.country_code = request.POST.get('country_code')
        contact.mobile_number = request.POST.get('mobile_number')
        contact.event_notification = request.POST.get('event_notification', 'ALL')
        contact.sos = 'sos' in request.POST
        contact.emergency_911 = 'emergency_911' in request.POST
        contact.timer = 'timer' in request.POST
        contact.safe_walk = 'safe_walk' in request.POST
        contact.status = request.POST.get('status', 'ACTIVE')
        contact.save()

        return redirect('contact_list')

    return render(request, 'app/form.html', {'contact': contact})


def delete_contact(request, id):
    contact = get_object_or_404(EmergencyContact, id=id)
    contact.delete()
    return redirect('contact_list')
