from rest_framework import serializers
from .models import     Training,BeejCentre,DragonFruitKishanAvedanDocAndDetail,DragonFruitKishanAvedan,VermicompostExpenseDetails,VermicompostKisanPersonalDetails,FencingLandDetails,BillingReportComponentPageno,MonthAttendanceReport,SalaryAttendanceReport,BillingItem, BillingReport,CenterComponentDetail,ComponentInvestment,Scheme,BeneficiaryRegistration,VikasKhandVidhanSabha,RegUser, RegUserActionLog,DemandGeneration,DemandByCenter,NurseryFinancial,NurseryPhysical,NurseryPhysicalRecipient
import json

from django.contrib.auth.hashers import make_password
class BillingItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = BillingItem
        fields = "__all__" 
        read_only_fields = ["center_id", "user_id"]
class LoginSerializer(serializers.Serializer):
    email_or_phone = serializers.CharField()
    password = serializers.CharField(write_only=True)

class BillingItemUpdateSerializer(serializers.Serializer):
    center_id = serializers.CharField()
    billing_date = serializers.DateField(required=False)
    bill_report_id = serializers.CharField()
    multiple_bills = serializers.ListField(
        child=serializers.ListField(
            child=serializers.CharField(),  # ["BILL-12345", "10"]
            min_length=2,
            max_length=2
        )
    )
    component_pageno = serializers.JSONField(required=False,allow_null=True)
class BillingItemMultiUserSerializer(serializers.Serializer):
    data = BillingItemUpdateSerializer(many=True)
class BillingReportSerializer(serializers.ModelSerializer):
    component_data = serializers.SerializerMethodField()

    class Meta:
        model = BillingReport
        fields = "__all__"

    def get_component_data(self, obj):
        normalized = []

        for comp in obj.component_data or []:

           
            if isinstance(comp, dict):
                normalized.append(comp)
                continue

          
            if isinstance(comp, list):
                normalized.append({
                    "bill_id": comp[0],
                    "sub_investment_name": comp[1],
                    "investment_name": comp[2],
                    "unit": comp[3],
                    "allocated_quantity": comp[4],
                    "rate": comp[5],
                    "updated_quantity": comp[6],
                    "buy_amount": comp[7],
                    "sold_amount": comp[8],
                    "source_of_receipt": comp[9],
                     "scheme_name": comp[10] if len(comp) > 10 else None,
                })

        return normalized
        
class CenterComponentDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = CenterComponentDetail
        fields = "__all__"
class ComponentInvestmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComponentInvestment
        fields = '__all__'

class SchemeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Scheme
        fields = '__all__'
        

class BeneficiaryRegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = BeneficiaryRegistration
        fields = "__all__"
        
class CenterLookupSerializer(serializers.ModelSerializer):
    class Meta:
        model = VikasKhandVidhanSabha
        fields = ["vikas_khand_name", "vidhan_sabha_name"]


class RegUserPasswordUpdateSerializer(serializers.ModelSerializer):
    user_id = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = RegUser
        fields = ["user_id", "password"]

    def validate_user_id(self, value):
        if not RegUser.objects.filter(user_id=value).exists():
            raise serializers.ValidationError("Invalid user_id")
        return value

    def update(self, instance, validated_data):
   
        user_id = validated_data.pop("user_id")

     
        old_data = json.dumps({"user_id": instance.user_id})

      
        instance.password = make_password(validated_data["password"])
        instance.save()

     
        request = self.context.get("request")
        ip_address = None
        if request:
            x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
            if x_forwarded_for:
                ip_address = x_forwarded_for.split(",")[0].strip()
            else:
                ip_address = request.META.get("REMOTE_ADDR")

       
        RegUserActionLog.objects.create(
            user_id=user_id,
            action="PASSWORD_UPDATE",
            old_data=old_data,
            new_data=json.dumps({"password": "updated"}),
            ip_address=ip_address 
        )

        return instance
        
        

class DemandGenerationSerializer(serializers.ModelSerializer):
    amount = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = DemandGeneration
        fields = "__all__"
        read_only_fields = ["id", "created_at", "amount"]

    def get_amount(self, obj):
        if obj.allocated_quantity is not None and obj.rate is not None:
            return obj.allocated_quantity * obj.rate
        
class DemandByCenterSerializer(serializers.ModelSerializer):
    demand = DemandGenerationSerializer(source="demand_id", read_only=True)
    class Meta:
        model = DemandByCenter
        fields = "__all__"

class NurseryFinancialSerializer(serializers.ModelSerializer):
    class Meta:
        model = NurseryFinancial
        fields = "__all__"
        
        
        
class NurseryPhysicalSerializer(serializers.ModelSerializer):
    class Meta:
        model = NurseryPhysical
        fields = "__all__"


class NurseryPhysicalRecipientSerializer(serializers.ModelSerializer):
    nursery_details = NurseryPhysicalSerializer(
        source="nursery_physical",
        read_only=True
    )

    class Meta:
        model = NurseryPhysicalRecipient
        fields = "__all__"
        read_only_fields = ["id", "created_at", "updated_at"]
        
from rest_framework import serializers

class BillingReportItemUpdateSerializer(serializers.Serializer):
    bill_id = serializers.CharField()
    updated_quantity = serializers.DecimalField(
        max_digits=10,
        decimal_places=2
    )


class BillingReportUpdateSerializer(serializers.Serializer):
    old_bill_report_id = serializers.CharField()
    new_bill_report_id = serializers.CharField(required=False)
    billing_date = serializers.DateField(required=False)
    status = serializers.CharField(required=False)
    component_pageno = serializers.JSONField(required=False,allow_null=True)
    multiple_bills = BillingReportItemUpdateSerializer(
        many=True,
        required=False
    )
    
    
    
    
    
    
    
    
############OTHER PART#######################

from rest_framework import serializers

from .models import (
    UdyanCropStandard,
    UdyanBill,
    UdyanBillItem,
)


class UdyanCropStandardSerializer(serializers.ModelSerializer):
 
    class Meta:
        model = UdyanCropStandard
        fields = "__all__"
        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]
 
    def validate(self, attrs):
        standard_total = attrs.get(
            "standard_total",
            getattr(self.instance, "standard_total", 0)
        )
 
        standard_subsidy = attrs.get(
            "standard_subsidy",
            getattr(self.instance, "standard_subsidy", 0)
        )
 
        if standard_total < 0:
            raise serializers.ValidationError({
                "standard_total": "Standard total cannot be negative."
            })
 
        if standard_subsidy < 0:
            raise serializers.ValidationError({
                "standard_subsidy": "Subsidy cannot be negative."
            })
 
        if standard_subsidy > standard_total:
            raise serializers.ValidationError({
                "standard_subsidy":
                    "Subsidy cannot be greater than standard total."
            })
 
        return attrs

class UdyanBillItemSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = UdyanBillItem
        fields = "__all__"


class UdyanBillSerializer(
    serializers.ModelSerializer
):

    crop_name = serializers.CharField(
        source="crop.crop_name",
        read_only=True
    )

    spacing = serializers.CharField(
        source="crop.spacing",
        read_only=True
    )

    items = UdyanBillItemSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = UdyanBill

        fields = [
            "id",
            "year",
            "crop",
            "crop_name",
            "spacing",
            "area",
            "plants",
            "calculation_basis",
            "rounding",

            "caste",
            "heading",
            "farmer_name",
            "father_husband_name",
            "date_of_birth",
            "village",
            "center",

            "bank_name_1",
            "account_number_1",
            "ifsc_1",

            "bank_name_2",
            "account_number_2",
            "ifsc_2",

            "aadhaar",
            "mobile",
            "pan",

            "supplier_name",
            "supplier_father_name",
            "supplier_village",

            "labour_name",
            "labour_father_name",
            "labour_village",

            "plant_total",
            "pit_total",
            "manure_quantity",
            "manure_total",

            "plant_subsidy",
            "pit_subsidy",
            "manure_subsidy",

            "farmer_contribution",
            "grand_total",
            "grand_subsidy",

            "items",

            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "plant_total",
            "pit_total",
            "manure_quantity",
            "manure_total",
            "plant_subsidy",
            "pit_subsidy",
            "manure_subsidy",
            "farmer_contribution",
            "grand_total",
            "grand_subsidy",
            "created_at",
            "updated_at",
        ]
        
from decimal import Decimal

from django.db.models import Sum


class CentreSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = BeejCentre

        fields = [
            "id",
            "name",
            "is_active",
        ]





from rest_framework import serializers
from .models import LibraryCategory, LibraryDocument      
class LibraryDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = LibraryDocument
        fields = ["id", "category", "title", "description", "file", "is_active", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]


class LibraryCategorySerializer(serializers.ModelSerializer):
    documents = LibraryDocumentSerializer(many=True, read_only=True)
    document_count = serializers.SerializerMethodField()

    class Meta:
        model = LibraryCategory
        fields = ["id", "name", "description", "is_active", "document_count", "documents", "created_at", "updated_at"]
        read_only_fields = ["id", "document_count", "documents", "created_at", "updated_at"]

    def get_document_count(self, obj):
        return obj.documents.filter(is_active=True).count()
    
    
from .models import MonthReport    
class MonthReportSerializer(serializers.ModelSerializer):

    class Meta:
        model = MonthReport
        fields = ["id", "month_report", "month", "financial_year", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]
        extra_kwargs = {"month_report": {"required": False, "allow_null": True}}
        
        
from rest_framework import serializers


from .models import CenterLink,CenterLinkDetail


class CenterLinkSerializer(serializers.ModelSerializer):

    class Meta:
        model = CenterLink
        fields = "__all__"
        

class CenterLinkDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = CenterLinkDetail
        fields = "__all__"
        
class SalaryAttendanceReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalaryAttendanceReport
        fields = "__all__"
        read_only_fields = ["id", "created_at", "updated_at"]
        
class MonthAttendanceReportSerializer(serializers.ModelSerializer):

    class Meta:
        model = MonthAttendanceReport
        fields = "__all__"
        


class BillingReportComponentPagenoSerializer(serializers.ModelSerializer):
    class Meta:
        model = BillingReportComponentPageno
        fields = "__all__"
        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

from .models import (
    FencingKisanPersonalDetails,
    FencingExpenseDetails,YojanaBudgetReport
)


class FencingKisanPersonalDetailsSerializer(serializers.ModelSerializer):

    class Meta:
        model = FencingKisanPersonalDetails
        fields = "__all__"

        read_only_fields = [
            "form_id",
            "created_at",
            "updated_at",
        ]


class FencingExpenseDetailsSerializer(serializers.ModelSerializer):

    class Meta:
        model = FencingExpenseDetails
        fields = "__all__"

        read_only_fields = [
            "form_id",
            "created_at",
            "updated_at",
        ]


class YojanaBudgetReportSerializer(serializers.ModelSerializer):

    class Meta:
        model = YojanaBudgetReport
        fields = "__all__"
        
class FencingLandDetailsSerializer(serializers.ModelSerializer):

    class Meta:
        model = FencingLandDetails
        fields = [
            "id",
            "land_nali",
            "area_hectare",
            "permissible_length",
            "pillars",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]
        
class VermicompostKisanPersonalDetailsSerializer(serializers.ModelSerializer):

    class Meta:
        model = VermicompostKisanPersonalDetails
        fields = "__all__"
        read_only_fields = [
            "form_id",
            "created_at",
            "updated_at"
        ]


class VermicompostExpenseDetailsSerializer(serializers.ModelSerializer):

    class Meta:
        model = VermicompostExpenseDetails
        fields = "__all__"
        read_only_fields = [
            "form_id",
            "created_at",
            "updated_at"
        ]
        
        
class DragonFruitKishanAvedanSerializer(serializers.ModelSerializer):

    class Meta:
        model = DragonFruitKishanAvedan
        fields = "__all__"


class DragonFruitKishanAvedanDocAndDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = DragonFruitKishanAvedanDocAndDetail
        fields = "__all__"
        
from .models import (
    KiwiKishanAvedan,
    KiwiKishanAvedanDocAndDetail
)


class KiwiKishanAvedanSerializer(serializers.ModelSerializer):

    class Meta:
        model = KiwiKishanAvedan
        fields = "__all__"


class KiwiKishanAvedanDocAndDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = KiwiKishanAvedanDocAndDetail
        fields = "__all__"
        
        
from .models import (
    KishanBeejHectareEquivalentCost,
    BeejAvantan,
    BeejVitaran,BeejYojan,
)


class KishanBeejHectareEquivalentCostSerializer(serializers.ModelSerializer):
    class Meta:
        model = KishanBeejHectareEquivalentCost
        fields = "__all__"


class BeejAvantanSerializer(serializers.ModelSerializer):
    class Meta:
        model = BeejAvantan
        fields = "__all__"


class BeejVitaranSerializer(serializers.ModelSerializer):
    class Meta:
        model = BeejVitaran
        fields = "__all__"
        
class BeejYojanSerializer(serializers.ModelSerializer):
    class Meta:
        model = BeejYojan
        fields = "__all__"
        
class TrainingSerializer(serializers.ModelSerializer):

    class Meta:
        model = Training
        fields = "__all__"
