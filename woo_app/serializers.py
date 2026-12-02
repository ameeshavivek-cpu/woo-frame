from rest_framework import serializers

from woo_app.models import WooModel


class WooSerializer(serializers.ModelSerializer):
    class Meta:
        model=WooModel
        fields='__all__'