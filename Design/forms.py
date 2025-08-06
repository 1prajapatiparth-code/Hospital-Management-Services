from django import forms
from . models import CityMst,DiseasesMST, SpecialityMST,HospitalInfo,AdminMst,AreaMst,HospitalEmployeeMst,DoctorInfo,PatientInfo,CaseInfo,CasedetailMst,LabEmployeeMst,ReportTypeInfo,LabReportMst
from django.core.exceptions import ValidationError

class CityForm(forms.ModelForm):
    class Meta:
        model=CityMst
        fields = "__all__"

class AreaForm(forms.ModelForm):
    class Meta:
        model = AreaMst
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super(AreaForm, self).__init__(*args, **kwargs)
        self.fields['CityName'].empty_label = '--Select--'

class DiseaseForm(forms.ModelForm):
    class Meta:
        model = DiseasesMST
        fields ="__all__"

class SpecialityForm(forms.ModelForm):
    class Meta:
        model=SpecialityMST
        fields ="__all__"

class HospitalForm(forms.ModelForm):
    Password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model=HospitalInfo
        fields ="__all__"

    def __init__(self, *args, **kwargs):
        super(HospitalForm, self).__init__(*args, **kwargs)
        self.fields['AreaName'].empty_label = '--Select--'

class AdminForm(forms.ModelForm):
    class Meta:
        model=AdminMst
        fields ="__all__"

class HospitalEmployeeForm(forms.ModelForm):
    Password = forms.CharField(widget=forms.PasswordInput)
#    exclude = ('Status',)

    class Meta:
        model=HospitalEmployeeMst
        fields ="__all__"
    
    def __init__(self, *args, **kwargs):
        super(HospitalEmployeeForm, self).__init__(*args, **kwargs)
        self.fields['HospitalName'].empty_label = '--Select--'

class DoctorInfoForm(forms.ModelForm):
    Password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model=DoctorInfo
        fields ="__all__"

    def __init__(self, *args, **kwargs):
        super(DoctorInfoForm, self).__init__(*args, **kwargs)
        self.fields['HospitalName'].empty_label = '--Select--'

    def __init__(self, *args, **kwargs):
        super(DoctorInfoForm, self).__init__(*args, **kwargs)
        self.fields['SpecialityName'].empty_label = '--Select--'

class PatientInfoForm(forms.ModelForm):
    Password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model=PatientInfo
        fields ="__all__"
 
    def __init__(self, *args, **kwargs):
        super(PatientInfoForm, self).__init__(*args, **kwargs)
        self.fields['CityName'].empty_label = '--Select--'

class CaseInfoForm(forms.ModelForm):
    class Meta:
        model=CaseInfo
        fields ="__all__"

    def __init__(self, *args, **kwargs):
        super(CaseInfoForm, self).__init__(*args, **kwargs)
        self.fields['PatientName'].empty_label = '--Select--'

    def __init__(self, *args, **kwargs):
        super(CaseInfoForm, self).__init__(*args, **kwargs)
        self.fields['DoctorName'].empty_label = '--Select--'

    def __init__(self, *args, **kwargs):
        super(CaseInfoForm, self).__init__(*args, **kwargs)
        self.fields['HospitalName'].empty_label = '--Select--'

class CasedetailForm(forms.ModelForm):
    class Meta:
        model=CasedetailMst
        fields ="__all__"

class LabEmployeeForm(forms.ModelForm):
    Password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model=LabEmployeeMst
        fields ="__all__"

class ReportTypeForm(forms.ModelForm):
 
    class Meta:
        model=ReportTypeInfo
        fields ="__all__"        

class LabReportForm(forms.ModelForm):
    class Meta:
        model=LabReportMst
        fields ="__all__"