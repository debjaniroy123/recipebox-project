from rest_framework import generics, mixins, filters, permissions
from django_filters.rest_framework import DjangoFilterBackend

from recipes.models import Recipe, Category
from .serializers import RecipeSerializer, CategorySerializer
from .permissions import OnlyStaffCanDelete


# ---------- categories: GenericAPIView + mixins ----------
# GenericAPIView knows the queryset and the serializer.
# each mixin adds one job (list, create, retrieve, update, destroy),
# and I connect the HTTP method to the job by hand in get(), post(), put() and delete()


class CategoryList(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    def get(self, request, *args, **kwargs):
        # ListModelMixin gives me list()
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        # CreateModelMixin gives me create()
        return self.create(request, *args, **kwargs)


class CategoryDetail(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin,
                     generics.GenericAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    # the url has <int:pk>, GenericAPIView looks for "pk" by default
    # this list replaces the default from settings.py, so IsAuthenticatedOrReadOnly is written again
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, OnlyStaffCanDelete]

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)


# ---------- recipes: concrete generic views ----------
# ListCreateAPIView is GenericAPIView + ListModelMixin + CreateModelMixin with get() and post()
# already written. So the whole view is only two lines


class RecipeList(generics.ListCreateAPIView):
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer

    # the three ways to narrow down the list
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    # ?category=1 and ?is_vegetarian=true  (django-filter)
    filterset_fields = ["category", "is_vegetarian"]
    # ?search=chicken  looks in the title and the cook
    search_fields = ["title", "cook"]
    # ?ordering=cost or ?ordering=-published_date (minus means biggest / newest first)
    ordering_fields = ["cost", "published_date"]


class RecipeDetail(generics.RetrieveUpdateDestroyAPIView):
    # GET, PUT, PATCH and DELETE for one recipe
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, OnlyStaffCanDelete]
