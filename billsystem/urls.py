from django.urls import path
from .views import TrainingAPIView,CentreListAPIView,FencingLandDetailsAPIView,FencingKisanDetailsAPIView,BillingReportComponentPagenoAPIView,UdyanCropStandardDetailAPIView,UdyanBillDetailAPIView,UdyanBillAPIView,UdyanCropStandardAPIView,DownloadMultipleReceiptsAPIView,UpdateBillingReportAPIView,BillingItemBulkUpload, BillingItemList,BillingReportList,NurseryPhysicalAPIView,NurseryPhysicalRecipientAPIView,RegUserPasswordUpdateAPIView,NurseryFinancialAPIView,BillingFormFilterAPIView,reguser_list,DemandGenerationAPIView,DemandByCenterAPIView,LoginAPIView,GetVikasKhandByCenterAPIView, UpdateBillingItemQuantity,CenterComponentDetailListAPIView,SchemeCreateAPIView,ComponentInvestmentCreateAPIView,BeneficiaryRegistrationAPIView,get_bank_details
from .views import KiwiKishanAvedanAPIView,DragonFruitKishanAvedanAPIView,CenterLinkAPIView, CenterLinkDetailAPIView,CenterLinkDetailCenterAPIView
from .views import (
    SalaryAttendanceReportAPIView,MonthAttendanceReportListAPIView,MonthAttendanceReportDetailAPIView,CenterListAPIView,
    SalaryAttendanceReportDetailAPIView,BeejYojanAPIView,
)
from .views import (
    KishanBeejHectareEquivalentCostAPIView,
    BeejAvantanAPIView,
    BeejVitaranAPIView,
)

from .views import (YojanaBudgetReportAPIView,
    
)
from .views import VermicompostKisanDetailsAPIView

from .views import (
    LibraryCategoryListCreateView,
    LibraryCategoryDetailView,
    LibraryDocumentListCreateView,
    LibraryDocumentDetailView,MonthReportListAPIView,MonthReportDetailAPIView,
)



urlpatterns = [
    path("billing-items/", BillingItemList.as_view(), name="billing-items"),
    path('login/',LoginAPIView.as_view(),name='login'),
    path("registration-items-upload/", BillingItemBulkUpload.as_view()),
    path("update-billing-item/",UpdateBillingItemQuantity.as_view(),name="update-billing-item"),
    path("report-billing-items/", BillingReportList.as_view(), name="billing-items"),
    path("center-components-list/", CenterComponentDetailListAPIView.as_view(), name="center-component-list"),
    path("component-list/", ComponentInvestmentCreateAPIView.as_view(), name="create_component_investment"),
    path("scheme-list/", SchemeCreateAPIView.as_view(), name="create_scheme"),
    path("component-list/", ComponentInvestmentCreateAPIView.as_view(), name="create_component_investment"),
    path("beneficiaries-registration/", BeneficiaryRegistrationAPIView.as_view(), name="beneficiary_registration"),
    path('get-bank-details/', get_bank_details, name='get-bank-details'),
    path("get-vikas-khand-by-center/", GetVikasKhandByCenterAPIView.as_view(),name="get_vikas_khand_by_center"),
    path("billing-form-filters/", BillingFormFilterAPIView.as_view(), name="billing_form_filters"),
    path("center-password-change/", RegUserPasswordUpdateAPIView.as_view(),name="center-password"),
    path("reguser-list/", reguser_list, name="reguser_list"),
    path("demand-generation/", DemandGenerationAPIView.as_view(), name="demand-generation"),
    path("demand-by-center/", DemandByCenterAPIView.as_view(), name="demand-by-center"),
    path("nursery-financial/", NurseryFinancialAPIView.as_view(), name="nursery-financial"),   
    path("nursery-physical/", NurseryPhysicalAPIView.as_view(), name="nursery-physical"),
    path("nursery-physical-recipients/", NurseryPhysicalRecipientAPIView.as_view(), name="nursery-physical-recipients"),
    path("billing-report/update/",UpdateBillingReportAPIView.as_view(),name="billing-report-update",),
    path("download-multiple-receipts/",DownloadMultipleReceiptsAPIView.as_view(),name="download-multiple-receipts",),
   
###OTHER PART################   
   
    path("udyan/crop-standards/",UdyanCropStandardAPIView.as_view(),name="udyan-crop-standards",),
    path("udyan/crop-standards/<int:pk>/",UdyanCropStandardDetailAPIView.as_view(),name="udyan-crop-standard-detail",),

    # Bills
    path("udyan/bills/",UdyanBillAPIView.as_view(),name="udyan-bills",),
    path("udyan/bills/<int:pk>/",UdyanBillDetailAPIView.as_view(),name="udyan-bill-detail",),
    
    path("centres/",CentreListAPIView.as_view(),name="kishan-beej-centres",),
    path("kishanbeej/centres/",CentreListAPIView.as_view(),name="kishan-beej-centres",),
   
    path("library/categories/",LibraryCategoryListCreateView.as_view(),name="library-categories"),
    path("library/categories/<int:pk>/",LibraryCategoryDetailView.as_view(),name="library-category-detail"),
    path("library/documents/",LibraryDocumentListCreateView.as_view(),name="library-documents"),
    path("library/documents/<int:pk>/",LibraryDocumentDetailView.as_view(),name="library-document-detail"),
    path("month-reports/",MonthReportListAPIView.as_view(),name="month-report-list"),
    path("month-reports/<int:pk>/",MonthReportDetailAPIView.as_view(),name="month-report-detail"),
    
    path("center-links/",CenterLinkAPIView.as_view(),name="center-links"),
    path("center-links/<int:pk>/",CenterLinkDetailAPIView.as_view(),name="center-link-detail"),
    path("center-link-details/",CenterLinkDetailAPIView.as_view(),name="center-link-details"),
    path("center-link-details-bycenter/",CenterLinkDetailCenterAPIView.as_view(),name="center-link-detail"),
    path("center-link-details-bycenter/<int:pk>/",CenterLinkDetailCenterAPIView.as_view(),name="center-link-detail"),
    path("salary-attendance-reports/",SalaryAttendanceReportAPIView.as_view(),name="salary-attendance-reports"),
    path("salary-attendance-reports/<int:pk>/",SalaryAttendanceReportDetailAPIView.as_view(),name="salary-attendance-report-detail"),
    path("month-attendance-reports/",MonthAttendanceReportListAPIView.as_view(),name="month-attendance-reports"),
    path("month-attendance-reports/<int:pk>/",MonthAttendanceReportDetailAPIView.as_view(),name="month-attendance-report-detail"),
    
    path("billing-report-component-pageno/",BillingReportComponentPagenoAPIView.as_view()),
    path("billing-report-component-pageno/<int:pk>/",BillingReportComponentPagenoAPIView.as_view()),
    path("fencing-kisan/",FencingKisanDetailsAPIView.as_view(),name="fencing-kisan"),
    path("yojana-budget-report/",YojanaBudgetReportAPIView.as_view(),name="yojana-budget-report"),
    path("fencing-land-details/", FencingLandDetailsAPIView.as_view(),name="vermicompost-land-details"),
    path("vermicompost-kisan/",VermicompostKisanDetailsAPIView.as_view(),name="vermicompost-kisan"),
    path("dragon-fruit-kisan/",DragonFruitKishanAvedanAPIView.as_view(),name="dragon-fruit-kisan"),
    path("kiwi-kishan-avedan/",KiwiKishanAvedanAPIView.as_view(),name="kiwi-kishan-avedan"),
    path("kishan-beej-manak/",KishanBeejHectareEquivalentCostAPIView.as_view(),name="kishan-beej-manak"),
    path("kishan-beej-avantan/",BeejAvantanAPIView.as_view(),name="beej-avantan"),
    path("kishan-beej-vitaran/",BeejVitaranAPIView.as_view(),name="beej-vitaran"),
    path("centers-dho/", CenterListAPIView.as_view(), name="center-list"),
     path(
        "beej-yojan/",
        BeejYojanAPIView.as_view(),
        name="beej-yojan"
    ),



    path("training/",TrainingAPIView.as_view(),name="training"),
]

