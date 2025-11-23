from django.views.generic import ListView, DetailView
from django.shortcuts import get_object_or_404
from .models import Post, Category

class CategoryMixin:
    """Mixin to add categories to context for the tabs."""
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Fetch all active categories sorted by name
        context['categories'] = Category.objects.filter(is_active=True).order_by('name')
        return context

class HomeView(CategoryMixin, ListView):
    model = Post
    template_name = 'post_list.html'
    context_object_name = 'posts'
    ordering = ['-created_at']

    def get_queryset(self):
        return Post.objects.filter(is_active=True).order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_tab'] = 'all'
        return context

class CategoryListView(CategoryMixin, ListView):
    model = Post
    template_name = 'post_list.html'
    context_object_name = 'posts'

    def get_queryset(self):
        self.category = get_object_or_404(Category, slug=self.kwargs['slug'], is_active=True)
        return Post.objects.filter(category=self.category, is_active=True).order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_tab'] = self.category.slug
        context['current_category'] = self.category
        return context

class PostDetailView(CategoryMixin, DetailView):
    model = Post
    template_name = 'post_detail.html'
    context_object_name = 'post'

    def get_queryset(self):
        return Post.objects.filter(is_active=True)
