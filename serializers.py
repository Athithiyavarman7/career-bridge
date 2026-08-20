from rest_framework import serializers
from .models import User,Application,Company,Jobs
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields='__all__'

class CompanySerializer(serializers.ModelSerializer):

    class Meta:
        model = Company
        fields = "__all__"
        read_only_fields=["owner"]


# -------------------------
# Jobs Serializer
# -------------------------
class JobsSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(
        source="company.name",
        read_only=True
    )

    class Meta:
        model = Jobs
        fields = [
            "id",
            "title",
            "company",
            "company_name",
            "location",
            "salary",
            "jobtype",
        ]
# -------------------------
# Application Serializer
# -------------------------
class ApplicationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Application
        fields = "__all__"
    


class RegisterSerializers(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=[
            "username",
            "password",
            "email",
            "role",
        ]

        extra_kwargs={
            "password":{
                "write_only":True
            }
        }

    def create(self,validated_data):
        password=validated_data.pop("password")
        user=User(**validated_data)
        user.set_password(password)
        user.save()
        return user