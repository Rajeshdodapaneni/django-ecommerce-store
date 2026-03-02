from django.views.generic import TemplateView

class  LoggedoutView(TemplateView):
    template_name='logged_out.html'