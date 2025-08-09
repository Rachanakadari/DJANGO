from rest_framework import serializers
from .models import Book  # type: ignore # Make sure 'Book' is the model you created

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'
