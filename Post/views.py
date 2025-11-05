from django.shortcuts import get_object_or_404, render
from django.views.generic import TemplateView, DeleteView, UpdateView, ListView, DetailView, FormView, CreateView
from .models import Post
from .forms import PostForm
# Create your views here

class HomeView(ListView):
    model = Post
    template_name = 'core/index.html'

    context_object_name = 'posts'
    paginate_by = 2
    paginate_orphans = 1

    # def get_queryset(self):
    #     query_set = super().get_queryset()
    #     # return query_set.filter(title__contains = 'salom') 

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(title__icontains=search) | queryset.filter(content__icontains=search)
        return queryset
    
class PostDetailView(DetailView):
    model = Post
    template_name = 'core/post_detail.html'
    context_object_name = 'post'
    # slug_field = 'slug'
    # slug_url_kwarg = 'soz' 

    # def get_object(self, query_set=None):
    #     query_set = Post.objects.filter(title__contains='salom')
    #     return get_object_or_404(Post, pk=2)
    

class PostFormView(FormView):
    form_class = PostForm
    template_name = 'core/post-create.html'
    success_url = '/'

    # def form_valid(self, form):
    #     title = form.cleaned_data['title']
    #     content =form.cleaned_data['content']
    #     slug =form.cleaned_data['slug']

    #     Post.objects.create(title=title, content=content, slug=slug)
    #     return super().form_valid(form)

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)


class PostCreateView(CreateView):
    model = Post
    fields = ['title', 'content', 'slug']
    template_name = 'core/post-create.html'
    success_url = '/'


class PostDeleteView(DeleteView):
    model = Post
    template_name = 'core/confirm.html'
    success_url ='/'

class PostUpdateView(UpdateView):
    model = Post
    fields = ['title', 'content', 'slug']
    template_name = 'core/post-create.html'
    success_url = '/'   