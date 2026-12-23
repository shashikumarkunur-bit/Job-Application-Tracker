from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, FormView, ListView, TemplateView, UpdateView

from .forms import JobApplicationForm
from .models import JobApplication


class SignUpView(FormView):
    template_name = 'registration/signup.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'applications/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        applications = JobApplication.objects.filter(user=self.request.user)
        counts = dict(
            applications.values('status')
            .annotate(total=Count('pk'))
            .values_list('status', 'total')
        )
        context.update({
            'total_count': sum(counts.values()),
            'interview_count': counts.get(JobApplication.Status.INTERVIEW, 0),
            'offer_count': counts.get(JobApplication.Status.OFFER, 0),
            'status_counts': [
                {'value': value, 'label': label, 'count': counts.get(value, 0)}
                for value, label in JobApplication.Status.choices
            ],
            'recent_applications': applications[:5],
        })
        return context


class ApplicationListView(LoginRequiredMixin, ListView):
    model = JobApplication
    template_name = 'applications/list.html'
    context_object_name = 'applications'
    paginate_by = 10

    def get_queryset(self):
        queryset = JobApplication.objects.filter(user=self.request.user)
        status = self.request.GET.get('status', '')
        valid_statuses = {value for value, _ in JobApplication.Status.choices}
        if status in valid_statuses:
            queryset = queryset.filter(status=status)
        search = self.request.GET.get('q', '').strip()
        if search:
            queryset = queryset.filter(
                Q(company__icontains=search) | Q(position__icontains=search)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['status_choices'] = JobApplication.Status.choices
        context['selected_status'] = self.request.GET.get('status', '')
        context['search_query'] = self.request.GET.get('q', '').strip()
        return context


class ApplicationCreateView(LoginRequiredMixin, CreateView):
    model = JobApplication
    form_class = JobApplicationForm
    template_name = 'applications/form.html'
    success_url = reverse_lazy('applications:list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class ApplicationUpdateView(LoginRequiredMixin, UpdateView):
    model = JobApplication
    form_class = JobApplicationForm
    template_name = 'applications/form.html'
    success_url = reverse_lazy('applications:list')

    def get_queryset(self):
        return JobApplication.objects.filter(user=self.request.user)


class ApplicationDeleteView(LoginRequiredMixin, DeleteView):
    model = JobApplication
    template_name = 'applications/confirm_delete.html'
    success_url = reverse_lazy('applications:list')

    def get_queryset(self):
        return JobApplication.objects.filter(user=self.request.user)
