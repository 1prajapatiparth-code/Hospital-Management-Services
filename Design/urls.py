from django.contrib import admin
from django.urls import path,include

from.import views
urlpatterns =[
    
    path('IndexView', views.IndexView, name="IndexView"),

    path('CityTrans', views.CityTrans, name="CityTrans"),
    path('CityDelete/<int:id>', views.CityDelete, name="CityDelete"),
    path('CityTrans/<int:id>', views.CityTrans, name="CityTrans"),
    path('CityList', views.CityList, name="CityList"),
    
    path('DiseasesTrans', views.DiseasesTrans, name="DiseasesTrans"),
    path('SpecialityTrans',views.SpecialityTrans,name="SpecialityTrans"),
    path('HospitalTrans',views.HospitalTrans,name="HospitalTrans"),
    path('AdminTrans',views.AdminTrans,name="AdminTrans"),
    path('AreaTrans',views.AreaTrans,name="AreaTrans"),
    path('HospitalEmployeeTrans',views.HospitalEmployeeTrans,name="HospitalEmployeeTrans"),
    path('DoctorInfoTrans',views.DoctorInfoTrans,name="DoctorInfoTrans"),
    path('PatientInfoTrans',views.PatientInfoTrans,name="PatientInfoTrans"),
    path('CaseInfoTrans',views.CaseInfoTrans,name="CaseInfoTrans"),
    path('CaseDetailTrans',views.CaseDetailTrans,name="CaseDetailTrans"),
    path('LabEmployeeTrans',views.LabEmployeeTrans,name="LabEmployeeTrans"),
    path('LabReportTrans',views.LabReportTrans,name="LabReportTrans"),

    path('Admindashboard', views.Admindashboard, name="Admindashboard"),
    path('Emppanelview', views.Emppanelview, name="Emppanelview"),
    path('Patientdasboard', views.Patientdasboard, name="Patientdasboard"),
    path('DoctorDashBoard', views.DoctorDashBoard, name="DoctorDashBoard"),

    path('userlist',views.userlist,name="userlist"),
    path('HospitalEmployeeTrans<int:id>',views.HospitalEmployeeTrans,name="HospitalEmployeeTrans"),

    path('fpw', views.fpw, name="fpw"),
    path('forgotpassword', views.forgotpassword, name="forgotpassword"),
    path('PCPW', views.PCPW, name="PCPW"),
    path('PChangePassword', views.PChangePassword, name="PChangePassword"),
    
#    path('HCPW', views.HCPW, name="HCPW"),
    path('HChangePassword', views.HChangePassword, name="HChangePassword"),

    path('DCPW', views.DCPW, name="DCPW"),
    path('DChangePassword', views.DChangePassword, name="DChangePassword"),

    path('CaseInfoViewDate',views.CaseInfoViewDate,name="CaseInfoViewDate"),

    path('CaseInfoView',views.CaseInfoView,name="CaseInfoView"),

    path('logout/', views.Logout, name='Logout'),
    path('', views.Login, name="Login"),
    path('ReprotTypeTrans', views.ReprotTypeTrans, name="ReprotTypeTrans"),
    path('ReportTypeList', views.ReportTypeList, name="ReportTypeList"),
    path('ReportTypeList/<int:id>', views.ReportTypeList, name="ReportTypeList"),
    
    path('LabEmployeeTrans', views.LabEmployeeTrans, name="LabEmployeeTrans"),
    path('LabReprotTrans', views.LabReprotTrans, name="LabReprotTrans"),
    path('LabDashBoard', views.LabDashBoard, name="LabDashBoard"),
    path('ReportView', views.ReportView, name="ReportView"),
    path('LChangePassword', views.LChangePassword, name="LChangePassword"),
    path('DCaseInfoView', views.DCaseInfoView, name="DCaseInfoView"),
    path('PatientNameView', views.PatientNameView, name="PatientNameView"),
    path('PatientViewCaseInfo/<int:id>', views.PatientViewCaseInfo, name="PatientViewCaseInfo"),
    path('SearchResultsView', views.SearchResultsView, name="SearchResultsView"),
    
]









